# -*- coding:utf-8 -*-
"""
峡谷英雄榜的网页入口。
在本目录运行 python app.py，浏览器打开 http://127.0.0.1:5000。
今天要写的函数在 services.py；本文件不用改。
对战区还有一版 match/case 写法演示，作业请用 if。
"""
import json
import os
import sys
import wave

from flask import Flask, jsonify, render_template, request

# 往上找放着语音零件的文件夹
_FINAL = os.path.dirname(os.path.abspath(__file__))

def _find_pbl(start):
    """从当前文件夹往上找，直到找到放着语音零件的那一层。"""
    d = start
    while True:
        if os.path.isdir(os.path.join(d, "iflytek_kit")):
            return d
        p = os.path.dirname(d)
        if p == d:
            return d
        d = p

_PBL = _find_pbl(_FINAL)          # 本工程目录（含 iflytek_kit）
_PROJ = os.path.dirname(_FINAL)                          # p1_hero_league
if _PBL not in sys.path:
    sys.path.insert(0, _PBL)

from iflytek_kit import tts_say          # noqa: E402
import services                          # noqa: E402
import ai_lab                            # noqa: E402
try:
    import extras_match                   # noqa: E402  match 版播报，需要 Python 3.10
except Exception:                         # 旧版本解释器直接跳过，主功能不受影响
    extras_match = None

app = Flask(__name__)

_DATA = os.path.join(_PBL, "data", "heroes.json")   # 本工程目录自带数据
_STATIC = os.path.join(_FINAL, "static")


def clean(obj):
    """空着的位置先当成没有内容，页面才能打开。"""
    if obj is Ellipsis:
        return None
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [clean(x) for x in obj]
    return obj


def _to_int(v):
    """读到字符串时转成整数，转不成按 0。"""
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return 0


def load_heroes():
    """从文件读出英雄列表。没有文件或读坏了就返回空榜。"""
    try:
        with open(_DATA, "r", encoding="utf-8") as f:
            heroes = json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []      # 文件读不出来就当空榜单，页面不崩
    for h in heroes:                   # 数值字段统一成整数，旧数据也能算战力
        if isinstance(h, dict):
            for k in ("atk", "defense", "mastery"):
                h[k] = _to_int(h.get(k, 0))
    return heroes


def save_heroes(heroes):
    """先把空位清掉，再把整份名单写进文件。"""
    os.makedirs(os.path.dirname(_DATA), exist_ok=True)
    payload = clean(heroes)
    tmp = _DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    os.replace(tmp, _DATA)


def speak_to_audio(text, name="board"):
    """把播报文案合成语音，存进 static，返回网页能打开的地址。"""
    if not text:
        return None
    os.makedirs(_STATIC, exist_ok=True)
    pcm = os.path.join(_STATIC, name + ".pcm")
    wav = os.path.join(_STATIC, name + ".wav")
    ok = tts_say(text, save_path=pcm)
    if not ok or not os.path.exists(pcm):
        return None
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(16000)
        with open(pcm, "rb") as f:
            w.writeframes(f.read())
    return "/static/" + name + ".wav"


@app.route("/")
def index():
    """打开峡谷英雄榜主页。"""
    return render_template("index.html")


@app.route("/api/heroes", methods=["GET"])
def list_heroes():
    """返回当前榜单（按战力排好）。"""
    cards = services.rank_heroes(load_heroes())
    return jsonify({"heroes": clean(cards)})


@app.route("/api/heroes", methods=["POST"])
def add_hero():
    """接收网页提交的英雄，整理后写入榜单。"""
    data = request.get_json() or {}
    hero = services.build_hero(data)
    heroes = load_heroes()
    heroes.append(hero)
    save_heroes(heroes)
    return jsonify({"ok": True, "hero": clean(services.hero_to_card(hero))})


@app.route("/api/board")
def board():
    """返回榜单；请求带 say=1 时再附上语音地址。"""
    cards = services.rank_heroes(load_heroes())
    if request.args.get("say") == "1":
        text = services.speak_board(cards)
        audio = speak_to_audio(text)
        return jsonify({"heroes": clean(cards), "audio": audio})
    return jsonify({"heroes": clean(cards)})


# ============================================================
# 现成增强（ai_lab.py，不用改）
# ============================================================
@app.route("/api/hero/talk", methods=["POST"])
def hero_talk():
    """按英雄信息生成出场台词，并可合成语音。"""
    data = request.get_json() or {}
    text = ai_lab.hero_talk(
        str(data.get("name", "无名英雄")),
        str(data.get("position", "全位置")),
        data.get("power", 0) or 0,
        str(data.get("tier", "青铜")),
    )
    return jsonify({"talk": text, "audio": speak_to_audio(text, "talk")})


@app.route("/api/heroes/recalc", methods=["POST"])
def recalc_heroes():
    """按页面上的权重滑块重算战力并重排榜单，不改存盘数据。"""
    data = request.get_json() or {}

    def _w(key, default):
        """把权重读成 0～1 之间的小数。"""
        try:
            v = float(data.get(key, default))
        except (TypeError, ValueError):
            v = default
        return max(0.0, min(1.0, v))          # 权重夹在 0~1

    w_atk, w_def, w_mas = _w("w_atk", 0.4), _w("w_def", 0.3), _w("w_mas", 0.3)
    cards = ai_lab.recalc_board(load_heroes(), w_atk, w_def, w_mas)
    return jsonify({"heroes": clean(cards),
                    "weights": {"atk": w_atk, "defense": w_def, "mastery": w_mas}})



@app.route("/api/battle")
def api_battle():
    """对战预测：调用 battle_compare。"""
    n1, n2 = request.args.get("a", ""), request.args.get("b", "")
    heroes = load_heroes()
    ha = next((h for h in heroes if h.get("name") == n1), None)
    hb = next((h for h in heroes if h.get("name") == n2), None)
    if not ha or not hb:
        return jsonify({"error": "英雄没找到，先看看榜单上有什么"}), 404
    try:
        result = services.battle_compare(ha, hb)
    except Exception as e:
        print("这里出错了（api_battle）：", type(e).__name__, e)
        result = None
    if not isinstance(result, dict):
        return jsonify({"text": "先把 battle_compare 写完，再点对战。"})
    return jsonify(clean(result))


@app.route("/api/battle_match")
def api_battle_match():
    """match 版对战预测。需要 Python 3.10。"""
    if extras_match is None:
        return jsonify({"text": "本机 Python 低于 3.10，match 版先跳过。if 版还能用。"})
    n1, n2 = request.args.get("a", ""), request.args.get("b", "")
    heroes = load_heroes()
    ha = next((h for h in heroes if h.get("name") == n1), None)
    hb = next((h for h in heroes if h.get("name") == n2), None)
    if not ha or not hb:
        return jsonify({"error": "英雄没找到，先看看榜单上有什么"}), 404
    try:
        result = extras_match.battle_compare_match(ha, hb)
    except Exception as e:
        print("这里出错了（api_battle_match）：", type(e).__name__, e)
        result = None
    if not isinstance(result, dict):
        return jsonify({"text": "先写完 calc_power，match 版才能算战力。"})
    return jsonify(clean(result))


@app.route("/api/banpick")
def api_banpick():
    """BP 助手：调用 ban_pick。"""
    name = request.args.get("name", "")
    heroes = load_heroes()
    hero = next((h for h in heroes if h.get("name") == name), None)
    if not hero:
        return jsonify({"error": "英雄没找到"}), 404
    tip = services.ban_pick(hero, heroes)
    return jsonify({"tip": clean(tip) if isinstance(tip, str) else ""})


if __name__ == "__main__":
    os.makedirs(_STATIC, exist_ok=True)
    if not load_heroes():
        # 榜单为空时，调用 console_seed 在控制台录入第一位英雄
        print("检测到榜单为空，进入首开引导……")
        try:
            seed = services.console_seed()
        except Exception as e:
            seed = None
            print("首开引导跳过（console_seed 未完成）：", e)
        if isinstance(seed, dict):
            save_heroes([seed])
            print("首开成功，第一位英雄已上榜！")
        else:
            print("（首开引导待完成：写好 services.py 的 console_seed 后，清空数据重启试试）")
    app.run(host="127.0.0.1", port=5000, debug=False)
