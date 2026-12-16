# -*- coding:utf-8 -*-
"""
峡谷英雄榜的业务逻辑（本课工作区）。
第1课的函数已经写好。今天写战力、段位、标签、对战预测。
写完在 PyCharm 里运行 app.py。改完要先停掉再运行一次，再刷新页面。
第3课才会重写排序、胜率、皇冠和播报，文件最后那几个先不要改。
"""


# ============ 第1课已经写好 ============
def build_hero(data):
    """把网页上填的名字和三项数字，收成一份英雄档案。"""
    hero = {
        "name": str(data.get("name", "")).strip() or "无名英雄",
        "position": str(data.get("position", "全位置")),
        "atk": int(data.get("atk", 0) or 0),
        "defense": int(data.get("defense", 0) or 0),
        "mastery": int(data.get("mastery", 0) or 0),
    }
    print("录入校验：" + hero["name"] + " | 攻击" + str(hero["atk"])
          + " 防御" + str(hero["defense"]) + " 熟练度" + str(hero["mastery"]))
    return hero


def hero_to_card(hero):
    """把英雄档案变成一张卡片，交给网页显示。"""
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
    }
    print("卡片已生成：" + name + "（" + position + "）")
    return card


def console_seed():
    """榜单为空时，在控制台问五件事，录入第一位英雄。"""
    print("=== 峡谷英雄榜 · 首开引导 ===")
    name = input("请输入第一位英雄的名字：") or "无名英雄"
    position = input("他打什么位置：") or "全位置"
    atk = input("攻击力（数字）：")
    defense = input("防御力（数字）：")
    mastery = input("熟练度（数字）：")
    hero = build_hero({"name": name, "position": position,
                       "atk": atk, "defense": defense, "mastery": mastery})
    hero_to_card(hero)
    print("首开成功，去浏览器看看榜单吧！")
    return hero


def sign_card(hero):
    """给卡片写一句签名，显示在签名区。"""
    return ""


# ============ 第2课要写的函数 ============
# --- 请完成 ---
def calc_power(atk, defense, mastery):
    """卡片上的战力。atk、defense、mastery 是三个整数，返回一个整数。

    return round(atk * 0.4 + defense * 0.3 + mastery * 0.3)
    80、70、90 得到 80。三个 90 得到 90。
    卡在两个整数正中间时，round 取偶数：1.5 得到 2，2.5 也得到 2。
    """
    # TODO[K02-基础] 基础：按上面公式算战力（1 行）

    return round(atk * 0.4 + defense * 0.3 + mastery * 0.3)
# --- 以上 ---



# --- 请完成 ---
def tier_of(power):
    """power 是战力。返回王者、宗师、大师、钻石、铂金、青铜里的一个。

    if / elif / else 从上往下，成立就 return。写 >=。
    90 及以上王者，80 及以上宗师，70 及以上大师，60 及以上钻石，50 及以上铂金，剩下青铜。
    90 是王者，89 是宗师，80 也是宗师。
    """
    # TODO[K02-基础] 基础：六段判定（约 10 行）


    if  power >= 90:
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
print(tier_of(90)) # 输出：王者
# --- 以上 ---


# --- 请完成 ---
def tag_of(hero):
    """hero 是字典。hero.get("atk", 0) 取攻击，没有就当 0。防御是 "defense"，熟练度是 "mastery"。

    tags = []
    熟练度 >= 800：tags.append("🏆绝活哥")
    攻击 >= 90：tags.append("⚔️输出机器")
    防御 >= 90：tags.append("🛡铁壁")
    len(tags) == 3 时，改成 ["🌟六边形战士"]
    一个都不够，返回 []

    攻击 90、防御 90、熟练度 100，得到 ["⚔️输出机器", "🛡铁壁"]。
    三个都够，得到 ["🌟六边形战士"]。
    """
    # TODO[K02-进阶] 进阶：按上面规则发标签（约 8 行）
    ...
# --- 以上 ---


# --- 请完成 ---
def battle_compare(a, b):
    """a、b 是两个英雄。字典里有 name、atk、defense、mastery。

    pa = calc_power(a.get("atk", 0), a.get("defense", 0), a.get("mastery", 0))
    pb 用 b 的三个数再算一次
    diff = pa - pb
    返回 {"pa": pa, "pb": pb, "diff": diff, "text": 一句话}
    页面上显示 text，两个名字都写进去。

    diff >= 30：话里写「碾压」，领先的点数就是 diff。
    diff <= -30：话里写「打不过」，落后的点数是 -diff。
    不然：话里写「五五开」，差多少用 abs(diff)。
    """
    # TODO[K02-进阶] 进阶：先算双方战力，再按三种情况拼文案（约 12 行）
    ...
# --- 以上 ---


# --- 请完成 ---
def ban_pick(hero, pool):
    """点「BP助手」时用。hero 是我方这一个英雄，字典。
    pool 是榜上的人，一个列表，里面每个也是字典。
    for h in pool 一个个拿出来，用 calc_power 算战力。

    返回一句话，写出禁谁。返回 "" 页面上就是空的。
    可以禁战力最高的，也可以禁和我方位置一样的，位置的键是 "position"。
    盖伦战力 90、亚瑟战力 80，可以返回「建议禁盖伦，战力最高」。
    """
    # TODO[K02-挑战] 挑战：设计你的选禁策略（行数不限）
    return ""
# --- 以上 ---


# ============ 临时版（第3课再写，不要改） ============
def rank_heroes(heroes):
    """临时版：只负责把英雄转成卡片，排序第3课再写。"""
    return [hero_to_card(h) for h in heroes]


def win_rate(hero):
    """临时版：胜率先都是 0，第3课再写。"""
    return 0


def is_mvp(power, max_power):
    """临时版：第3课和排序一起做。"""
    return False


def speak_board(cards):
    """临时版：只报第一名，第3课再写完整播报。"""
    if cards:
        return "本周第一名：" + cards[0].get("name", "?")
    return None
