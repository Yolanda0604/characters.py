# -*- coding:utf-8 -*-
"""
峡谷英雄榜的台词与公式实验室。
页面上的「出场台词」和「权重滑块重排榜单」用的是这里的函数。
没填接口账号时，先用准备好的示例句子。
"""
import os
import sys

# 相对定位工程根（与 app.py 同款找法：优先用本 final 自带的 kit）
_HERE = os.path.dirname(os.path.abspath(__file__))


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


_PBL = _find_pbl(_HERE)
if _PBL not in sys.path:
    sys.path.insert(0, _PBL)

from iflytek_kit import spark_chat          # noqa: E402
from iflytek_kit import mock as _mock       # noqa: E402
import services                              # noqa: E402


def hero_talk(name, position, power, tier):
    """按名字、位置、战力、段位生成一句出场台词。"""
    prompt = (
        "你是热血电竞解说。英雄「%s」（位置：%s，战力：%s，段位：%s）即将登场，"
        "请生成一句不超过40字的登场解说词，要燃、有画面感，只输出解说词本身。"
        % (name, position, power, tier)
    )
    text = spark_chat(prompt)
    # 无凭证走 MOCK 时，星火返回通用应援文案，换成英雄味儿的兜底台词
    if not text or str(text).strip() == _mock.MOCK_SPARK_TEXT:
        text = ("峡谷震动！%s%s 以 %s 战力登临%s，"
                "全场观众起立，高呼他的名字！" % (position, name, power, tier))
    return str(text).strip()


def _safe_card(h):
    """整理成一张卡片。整理失败就交回一张空白卡片。"""
    try:
        card = services.hero_to_card(h)
        if isinstance(card, dict):
            return card
    except Exception as e:
        print("这里出错了（_safe_card）：", type(e).__name__, e)
        pass
    return {"name": h.get("name", "?"), "position": h.get("position", "?"),
            "welcome": "", "power": 0, "tier": None, "mvp": False}


def _safe_tier(power):
    """按战力查出段位。查不到就交回空。"""
    try:
        t = services.tier_of(power)
        return None if t is Ellipsis else t
    except Exception as e:
        print("这里出错了（_safe_tier）：", type(e).__name__, e)
        return None


def _to_num(v):
    """把读到的内容变成数字。读不成就当 0。"""
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def _weighted_power(h, w_atk, w_def, w_mas):
    """按攻击 40%、防御 30%、熟练度 30% 做加权平均，算出战力。"""
    atk = _to_num(h.get("atk", 0))
    defense = _to_num(h.get("defense", 0))
    mastery = _to_num(h.get("mastery", 0))
    try:
        p = services.calc_power(atk, defense, mastery, w_atk, w_def, w_mas)
        if isinstance(p, (int, float)):
            return round(p)
    except Exception as e:
        print("这里出错了（_weighted_power）：", type(e).__name__, e)
        pass
    return round(atk * w_atk + defense * w_def + mastery * w_mas)


def recalc_board(heroes, w_atk, w_def, w_mas):
    """按权重重算每位英雄的战力并重新排名，交回卡片列表。"""
    total = w_atk + w_def + w_mas
    if total <= 0:                       # 三个滑块全拉到 0 的兜底
        w_atk, w_def, w_mas = 0.4, 0.3, 0.3
        total = 1.0
    w_atk, w_def, w_mas = w_atk / total, w_def / total, w_mas / total

    cards = []
    for h in heroes:
        card = _safe_card(h)              # 复用答案生成基础卡片
        card["power"] = _weighted_power(h, w_atk, w_def, w_mas)
        card["tier"] = _safe_tier(card["power"])
        card["mvp"] = False
        cards.append(card)

    n = len(cards)                        # 手写按战力降序排
    for i in range(n):
        for j in range(i + 1, n):
            if cards[i]["power"] < cards[j]["power"]:
                cards[i], cards[j] = cards[j], cards[i]
    if cards:
        cards[0]["mvp"] = True
    return cards
