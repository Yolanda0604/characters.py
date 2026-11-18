# -*- coding:utf-8 -*-
"""
峡谷英雄榜的业务逻辑（本课工作区）。
今天要写下面 4 个函数。写完双击 启动.bat，打开 http://127.0.0.1:5000 看效果。
战力、段位、排序相关函数先保持现在这样。
"""


# ============ 第1课要写的函数 ============
# --- 请完成 ---
def build_hero(data):
    """网页提交之后，把填的内容收成一份英雄档案。

    传进来的 data 是字典，里面的值都是文字，还不是数字。键有：
        "name" 名字，"position" 位置，"atk" 攻击，"defense" 防御，"mastery" 熟练度。

    返回一个字典，必须有这五个键。三个数字必须是整数，不能是文字。

    要做的事：
        1. 名字写成 name.strip()，去掉两头空格。文字 " 盖伦 " 会变成 "盖伦"。去掉之后是空的，就用「无名英雄」。
        2. 位置没填，就用「全位置」。
        3. 攻击、防御、熟练度写成 int(...)。int("80") 把文字 80 变成整数 80。
           取值写成 data.get("atk", 0)：按键 "atk" 去拿。没有这个键，就用 0，不会报错。
        4. 整理完打印一行，字要和下面这句一样：
           录入校验：盖伦 | 攻击80 防御90 熟练度0

    对一下：name 是「盖伦」，atk 是文字 "80"，defense 是 "90"，mastery 是 "0"。
    返回里的 atk 是整数 80。
    """
    # TODO[K01-基础] 基础：按上面 3 条要求完成（7 行左右）
    hero = {
        "name":data.get ("name", "" ),
        "position":data.get("position", "全位置"),
        "atk": int(data.get("atk", 0)),
        "defense": int(data.get("defense", 0)),
        "mastery": int(data .get ("mastery", 0)),
    }
    print(hero )
    return hero
# --- 以上 ---


# --- 请完成 ---
def hero_to_card(hero):
    """把一份英雄档案变成网页上的一张卡片。

    传进来的 hero 是字典，已经有 "name"、"position"、"atk"、"defense"、"mastery"。
    返回的卡片也是字典。welcome 会显示在卡片上。

    你要写的是名字、位置、欢迎语，和两处 print。
    power、tier、tags、sign 那几行已经写好，不用改，也不用自己算战力。

    要做的事：
        1. name 用 hero.get("name", "无名英雄")。这是按键去拿，没有 "name" 就用「无名英雄」。
           position 用 hero.get("position", "全位置")，没有位置就用「全位置」。
        2. 欢迎语拼成「欢迎来到峡谷，盖伦！」，先 print 这一句。
        3. 卡片做好之后再 print：卡片已生成：盖伦（上单）

    对一下：名字是盖伦、位置是上单。welcome 是「欢迎来到峡谷，盖伦！」。
    控制台先打出欢迎语，再打出「卡片已生成：盖伦（上单）」。
    """
    # TODO[K01-基础] 基础：完成两处取值、拼接和打印（5 行）
    name = hero.get("name", "无名英雄")
    position = hero.get("position", "全位置")
    welcome =f"欢迎来到峡谷，{name}！"
    print( welcome)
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
    print(f"卡片已生成: {name}({position}{hero.get("atk", 0), hero.get("defense", 0), hero.get("mastery", 0)})")
    return card
# --- 以上 ---


# --- 请完成 ---
def console_seed():
    """榜单还是空的时候，程序一启动就会问你，用来录入第一位英雄。不用自己去调用它。

    没有参数。返回 build_hero 整理好的那份英雄字典。

    按这个顺序写：
        1. print「=== 峡谷英雄榜 · 首开引导 ===」
        2. 用 input 问五次：名字、位置、攻击力、防御力、熟练度。
           名字直接回车，就当「无名英雄」。位置直接回车，就当「全位置」。
        3. 五个答案装进字典，键是 "name"、"position"、"atk"、"defense"、"mastery"，交给 build_hero。
        4. 再把 build_hero 的结果交给 hero_to_card。这一步是为了在控制台打出欢迎语。
        5. print「首开成功，去浏览器看看榜单吧！」，return 的仍是那份英雄字典，不是卡片。

    对一下：问攻击力时输入 80。控制台会打出 build_hero 的「录入校验：...」，再打出欢迎语。
    """
    # TODO[K01-进阶] 进阶：按 5 步要求完成（10 行左右）
    ...
# --- 以上 ---


# --- 请完成 ---
def sign_card(hero):
    """给这张卡片写一句签名。网页签名区显示你返回的那句话。

    传进来的 hero 是字典，至少有 "name"。
    返回一句文字。返回 "" 时，签名区是空的。

    没有固定句子。可以用名字拼。名字是盖伦时，可以返回「盖伦，请求出战」。
    """
    # TODO[K01-挑战] 挑战：设计你的签名（1~5 行）
    return ""
# --- 以上 ---


# ============ 临时版（后面两课再写，不要改） ============
def calc_power(atk, defense, mastery):
    """临时版：战力先都是 0，下一课再用运算符重写。"""
    return 0


def tier_of(power):
    """临时版：段位先都是青铜，下一课再用条件语句重写。"""
    return "青铜"


def tag_of(hero):
    """临时版：还没有标签，下一课再做。"""
    return []


def rank_heroes(heroes):
    """临时版：只负责把英雄转成卡片，排序以后再补。"""
    return [hero_to_card(h) for h in heroes]


def win_rate(hero):
    """临时版：胜率先都是 0，以后再重写。"""
    return 0


def speak_board(cards):
    """临时版：只报第一名，以后再写完整播报。"""
    if cards:
        return "本周第一名：" + cards[0].get("name", "?")
    return None
