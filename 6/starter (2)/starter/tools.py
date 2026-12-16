# -*- coding:utf-8 -*-
"""
打 call 应援箱的工具函数。
口号、积分那一行、名片、名次徽章写在这个文件里。网页上的每一张粉丝卡片都会用到。
services.py 最上面会用 from tools import 把这四个函数引进去。
每一段写着：页面上哪里会变、要做的事、写对时的结果。def 那一行也自己写。
"""
import start_pythonwin
from scripts.setup_d import base


# --- 请完成 ---
# TODO[第1课-基础] make_slogan(name, style="热血", *extras, **opts)
#
# 页面上：海报最上面的那句大字。改「爱豆」「口气」「句尾加上」「句首加上」，大字马上跟着变。
#
# 要做的事：
#     1. 按口气 style 选一句，「小星」换成传进来的 name：
#            热血    小星，冲鸭！
#            温柔    小星，要好好的呀～
#            中二    小星，吾辈应援之魂不灭！
#            其他    小星，加油！
#     2. extras 里有词时，用顿号连成【走花路、大发】，接在句尾。没有词就不加。
#     3. opts 里有 prefix 时，把它放在整句最前面。
#     4. 打印一行核对，例如：口号核对：小星，冲鸭！
#     5. return 这句口号。
#
# 用得上的写法：
#     "、".join(extras)     把几个词用顿号连起来。extras 是 ("走花路", "大发") 时，得到 走花路、大发
#     opts.get("prefix")    从 opts 里拿 prefix。没有传 prefix 时得到 None，放进 if 里算不成立。
#
# 写对时：
#     make_slogan("小星")                              小星，冲鸭！
#     make_slogan("小星", "温柔")                       小星，要好好的呀～
#     make_slogan("小星", "热血", "走花路", "大发")      小星，冲鸭！【走花路、大发】
#     make_slogan("小星", "热血", prefix="♥")           ♥小星，冲鸭！
# --- 以上 ---
def make_slogan(name,style="热血", *extras, **opts):
    name = input("爱豆名：")
    style=input("热血","中二","温柔","其他")
    if style =="热血":
        base = "，冲鸭！"
    elif style =="中二":
        base ="，吾辈应援之魂不灭！"
    elif style =="温柔":
        base ="，要好好的呀～"
    else:
        base = "{name}，加油！"
    if extras :
        extra_str ="、".join(extras)
        base = base + "【{extra_str}】"
    prefix = opts.get("prefix")
    if prefix is not None:
        base = prefix + base

    print("口号核对：{base}")
    return base

    # --- 请完成 ---
# TODO[第1课-基础] format_score(fan)
#
# 页面上：海报左下角名单里的每一行。
#
# fan 是一位粉丝，写成字典，例如 {"fan": "小美", "score": 140}。
#
# 要做的事：
#     1. 取出名字和分数。没有名字就用「匿名」，没有分数就当 0。
#     2. 按分数定称呼：100 分及以上「铁血粉」，50 分及以上「中坚粉」，大于 0「新粉」，其他「路人粉」。
#     3. 拼成「小美 · 140 分（铁血粉）」。圆点两边各一个空格。
#     4. 打印一行核对，例如：积分核对：小美 · 140 分（铁血粉）
#     5. return 这一行。
#
# 用得上的写法：
#     fan.get("fan", "匿名")            按键拿值。字典里没有这个键时得到「匿名」，不会报错。
#     int(fan.get("score", 0) or 0)     没有分数、或分数是空的，都当 0，再变成整数。
#
# 写对时：
#     format_score({"fan": "小美", "score": 140})    小美 · 140 分（铁血粉）
#     format_score({"fan": "大熊", "score": 50})     大熊 · 50 分（中坚粉）
#     format_score({"fan": "路人", "score": 0})      路人 · 0 分（路人粉）
# --- 以上 ---
def format_score(fan):
    name = fan.get("fan", "匿名")
    score = int(fan.get("score", 0) or 0)
    if score >= 100:
        title = "铁血粉"
    elif score >= 50:
        title = "中坚粉"
    elif score > 0:
        title = "新粉"
    else:
        title = "路人粉"
    line = f"{name} · {score} 分（{title}）"
    return line


# --- 请完成 ---
# TODO[第1课-基础] fan_card(fan, style="热血")
#
# 页面上：名片不直接显示。它放在灯牌字典的 card 里，fan_to_card 会调用它。
#
# 要做的事：
#     1. 星星颗数 = 分数 // 20，最多 5 颗。
#     2. 星星一共写 5 颗，实心 ★ 在前，空心 ☆ 补满。140 分是 ★★★★★，60 分是 ★★★☆☆。
#     3. 五行依次是：
#            ╔══════ 粉丝名片 ══════╗
#              小美 · 140 分（铁血粉）
#              热度 ★★★★★
#              口号 小美，冲鸭！
#            ╚═══════════════════╝
#        第 2 行调用 format_score(fan)。第 4 行调用 make_slogan(名字, style)。不要自己再拼一遍。
#        中间三行前面各空两格。
#     4. return 这五行连成的一段字。
#
# 用得上的写法：
#     "★" * 3                  字符串乘数字，就是重复几遍，得到 ★★★
#     "\n".join(lines)         把列表 lines 里的几行，用换行连成一段。
#
# 写对时：
#     fan_card({"fan": "小美", "score": 140}) 的第 2 行是「  小美 · 140 分（铁血粉）」，第 3 行是「  热度 ★★★★★」。
# --- 以上 ---
def fan_card(fan, style="热血"):
    name = fan.get("name")
    score = int(fan.get("score", 0) or 0)
    star_count = score // 20
   if star_count >= 5
       star_count = 5
star_str= "★" * star_count
slogan = make_slogan("name, style")
lines = [
        "===粉丝名片 ===",
        "  热度 " + star_str,
        "  口号 " + slogan,
        "==============" ]
card_text = "\n".join(lines)


# --- 请完成 ---
# TODO[第1课-基础] rank_tag(rank)
#
# 页面上：每块灯牌下面的小字，和名单每一行右边的身份。
#
# 要做的事：
#     rank 是名次。名次是 1，return「C位」。名次是 2 或 3，return「前排」。其他名次 return「气氛组」。
#
# 写对时：
#     rank_tag(1)  C位        rank_tag(3)  前排        rank_tag(4)  气氛组
# --- 以上 ---
def rank_tag(rank):
    if rank == 1:
        return "C位"
    elif rank == 2or rank == 3:
        return "前排"
    else:
        return "气氛组"


