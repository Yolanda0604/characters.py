# -*- coding:utf-8 -*-
"""
峡谷英雄榜的业务逻辑（本课工作区）。
前面录入和战力相关函数都写好了。今天写排序、胜率、皇冠、完整播报，再加一个十连抽。
写完在 PyCharm 里运行 app.py。改完要先停掉再运行一次，再刷新页面。
"""
import random

from rich.ansi import line
from streamlit import context
from xlwings.pro.reports.filters import top


# ============ 第1课已经写好 ============
def build_hero(data):
    """把网页上填的名字和三项数字，收成一份英雄档案。"""
    hero = {
        "name": str(data.get("name", "")).strip() or "无名英雄",
        "position": str(data.get("position", "全位置")),
        "atk": int(data.get("atk", 0) or 0),
        "defense": int(data.get("defense", 0) or 0),
        "mastery": int(data.get("mastery", 0) or 0),
        "wins": int(data.get("wins", 0) or 0),
        "games": int(data.get("games", 0) or 0),
    }
    print("录入校验：" + hero["name"] + " | 攻击" + str(hero["atk"])
          + " 防御" + str(hero["defense"]) + " 熟练度" + str(hero["mastery"])
          + " 胜场" + str(hero["wins"]) + " 场次" + str(hero["games"]))
    return hero


def console_seed():
    """榜单为空时，在控制台问五件事，录入第一位英雄。"""
    print("=== 峡谷英雄榜 · 首开引导 ===")
    name = input("请输入第一位英雄的名字：") or "无名英雄"
    position = input("他打什么位置：") or "全位置"
    atk = input("攻击力（数字）：")
    defense = input("防御力（数字）：")
    mastery = input("熟练度（数字）：")
    wins = input("胜场（数字，没有就填 0）：")
    games = input("总场次（数字，没有就填 0）：")
    hero = build_hero({"name": name, "position": position,
                       "atk": atk, "defense": defense, "mastery": mastery,
                       "wins": wins, "games": games})
    hero_to_card(hero)
    print("首开成功，去浏览器看看榜单吧！")
    return hero


def sign_card(hero):
    """给卡片写一句签名，显示在签名区。"""
    return ""


# ============ 第2课已经写好 ============
def calc_power(atk, defense, mastery):
    """按攻击 40%、防御 30%、熟练度 30% 做加权平均，再用 round 收成整数。"""
    return round(atk * 0.4 + defense * 0.3 + mastery * 0.3)


def tier_of(power):
    """按战力定段位，从青铜到王者。"""
    if power >= 90:
        return "王者"
    elif power >= 80:
        return "宗师"
    elif power >= 70:
        return "大师"
    elif power >= 60:
        return "钻石"
    elif power >= 50:
        return "铂金"
    else:
        return "青铜"


def tag_of(hero):
    """按三项数值给英雄贴标签。"""
    tags = []
    if hero.get("mastery", 0) >= 800:
        tags.append("🏆绝活哥")
    if hero.get("atk", 0) >= 90:
        tags.append("⚔️输出机器")
    if hero.get("defense", 0) >= 90:
        tags.append("🛡铁壁")
    if len(tags) == 3:
        tags = ["🌟六边形战士"]
    return tags


def battle_compare(a, b):
    """比较两个英雄的战力，交回差距和一句预测文案。"""
    pa = calc_power(a.get("atk", 0), a.get("defense", 0), a.get("mastery", 0))
    pb = calc_power(b.get("atk", 0), b.get("defense", 0), b.get("mastery", 0))
    diff = pa - pb
    if diff >= 30:
        text = a["name"] + " 碾压局！领先 " + str(diff) + " 点战力，" + b["name"] + " 建议避战发育。"
    elif diff <= -30:
        text = a["name"] + " 危险了！落后 " + str(-diff) + " 点战力，这波打不过 " + b["name"] + "。"
    else:
        text = "五五开！" + a["name"] + " 和 " + b["name"] + " 只差 " + str(abs(diff)) + " 点战力，全看操作。"
    return {"pa": pa, "pb": pb, "diff": diff, "text": text}


def ban_pick(hero, pool):
    """按我方英雄和榜单，给出一句禁选建议。"""
    return ""


# ============ 第3课要写的函数 ============
# --- 请完成 ---
def hero_to_card(hero):
    """卡片里补一行："rate": win_rate(hero)
    网页上的胜率读的就是 rate。
    """
    name = hero.get("name", "无名英雄")
    position = hero.get("position", "全位置")
    welcome = "欢迎来到峡谷，" + name + "！"
    print(welcome)
    power = calc_power(hero.get("atk", 0), hero.get("defense", 0), hero.get("mastery", 0))
    card = {
        "name": name,
        "position": position,
        "welcome": welcome,
        "power": power,
        "tier": tier_of(power),
        "mvp": False,
        "tags": tag_of(hero),
        "sign": sign_card(hero),
        # TODO[K03-基础] 基础：补一行：键 ，"rate": win_rate(hero)值是 win_rate(hero) 算出来的胜率
        "rate": win_rate(hero),
    print("卡片已生成：" + name + "（" + position + "）")
    return card
# --- 以上 ---


# --- 请完成 ---
def win_rate(hero):
    """hero["wins"] 是胜场，hero["games"] 是总场次。网页上面有这两个框。

    wins = hero.get("wins", 0)
    games = hero.get("games", 0)
    没有这一项，get 得到的就是 0。
    games 是 0 就 return 0，不能除。
    否则 return round(wins / games * 100)

    疾风剑豪 32 胜 41 场，返回 78。武器大师 0 和 0，返回 0。胜场 8、总场次 10，返回 80。
    """
    # TODO[K03-基础] 基础：按上面规则算胜率（约 4 行）
    wins = hero.get("wins", 0)
    games = hero.get("games", 0)
    if  games == 0:
     return 0
    return round(wins / games * 100)
# --- 以上 ---


# --- 请完成 ---
def rank_heroes(heroes):
    """cards 已经有了。战力是 cards[i]["power"]。排完 return cards。

    不要用 sorted。两层 for：
    外层 i 从 0 开始。top 先写成 i。
    内层 j 从 i + 1 往后，cards[j]["power"] 更大，就把 top 改成 j。
    交换：cards[i], cards[top] = cards[top], cards[i]
    排完，最高战力是 cards[0]["power"]。一张都没有就当 0。
    再 for 一遍：c["mvp"] = is_mvp(c["power"], 最高战力)

    70、90、80 排完是 90、80、70。只有 90 那张 mvp 是 True。
    """
    cards = [hero_to_card(h) for h in heroes]
    # TODO[K03-基础] 基础：选择排序 + 给第一名戴皇冠（约 10 行）
    for i in range(len(cards ) ):
        top = i
        for j in range(i + 1,len(cards)):
          if cards[j]["power"]>cards[top]["power"]:
            top = j
    cards[i], cards[top] = cards[top], cards[i]

    if len(cards ) ==0:
        max_power = 0
    else:
        max_power=cards[0]["power"]
        for c in cards:
            c["mvp"] = is_mvp(c["max power"])
    return cards
# --- 以上 ---


# --- 请完成 ---
def is_mvp(power, max_power):
    """这张卡戴不戴皇冠。power 是这张的战力，max_power 是全场最高。

    return max_power > 0 and power >= max_power
    90 和 90 是 True。80 和 90 是 False。0 和 0 是 False。
    战力全是 0，不能人人都当第一。
    """
    # TODO[K03-基础] 基础：一行判定（想想为什么 max_power 是 0 时不能有 MVP)
    return max_power > 0 and power >= max_power

# --- 以上 ---


# --- 请完成 ---
def speak_board(cards):
    """点播报时读这句。cards 是排好的卡片，每张有 name 和 power。没有人就 return None。

    三个人念成：
    本周峡谷英雄榜！第一名 盖伦，战力 90；第二名 亚瑟，战力 80；第三名 无名英雄，战力 70。
    超过 3 人，句号后再加「其他召唤师继续加油，下周榜单见！」
    只有 2 人就念两名，不要去拿第三张。

    parts = []
    i 从 0 到 2，i < len(cards) 才 append。
    "一二三"[i] 是一、二、三。
    "；".join(parts) 把几句接上。前面加「本周峡谷英雄榜！」，后面加「。」

    下面三行是旧的，写好自己的就删掉。
    """
    # TODO[K03-基础] 基础：完整播报（约 10 行）。下面三行是临时版，写好后删掉：
    if not cards:
      return None
parts = []
rank_words="一二三"
for i in range (3):
    if i < len(cards):
        c = cards[i]
       line = f"第{rank_words[i]}名 {c['name']}，战力 {c['power']}"
    parts.append(line)
 context = "；".join(parts)
text ="本周峡谷英雄榜！"+context+"。"
if len(cards)>3:
    text +="其他召唤师继续加油，下周榜单见！"
    return text
# --- 以上 ---


# --- 请完成 ---
def lucky_draw(n=10):
    """抽 n 次，默认 10。这一次里面的 10 张连着数。再点一次按钮，从头算，不接上次。

    miss = 0
    抽 n 次：
    miss 已经到 9，这次出 "SSR"，miss 归零
    不然 random.random() < 0.06，也出 "SSR"，miss 归零
    不然出 "R"，miss 加 1

    返回 {"results": 这 n 个结果, "ssr": results.count("SSR")}
    只有这一次里面连着 9 张 "R"，下一张才一定是 "SSR"。中途出过 "SSR"，就重新数。
    """
    # TODO[K03-进阶] 进阶：抽奖 + 保底（约 12 行）
    return {"results": [], "ssr": 0}
# --- 以上 ---


# --- 请完成 ---
def season_sim(rounds=12):
    """打 rounds 轮，默认 12。每点一次都从 60 分重新开始，不接上次。

    score = 60，连胜 streak = 0，最长 best = 0
    random.random() < 0.5 算赢：score 加 8，streak 加 1，比 best 长就记下
    不然算输：score 减 6，streak 归零。best 不要清。
    每轮结束把 score 放进 points

    返回 {"points": points, "best_streak": best, "final": score}
    两轮都赢：points 是 [68, 76]，best_streak 是 2，final 是 76。
    加减分可以改，这三个名字别改。
    """
    # TODO[K03-挑战] 挑战：设计你的赛季（行数不限）
    return {"points": [], "best_streak": 0, "final": 0}
# --- 以上 ---
