# -*- coding:utf-8 -*-
"""
打 call 应援箱。
海报和灯牌在这个文件里写，排序、全场、达标和喊出来也在这里写。
口号、积分、名片、徽章在 tools.py，这个文件最上面把它们引进来。
写完保存，在 PyCharm 里运行 app.py，浏览器打开 http://127.0.0.1:5000 。
不要改 app.py。
"""
from datashader import by
from holoviews import opts
from rich import style

from L1.cases.学2_宿舍步数榜_答案 import line
from tools import fan_card, format_score, make_slogan, rank_tag


# --- 请完成 ---
# TODO[第1课-基础] make_poster(idol, fans, style="热血", **opts)
#
# 页面上：舞台左边的整张海报。海报第 1 行是标题，第 2 行就是那句大字，再往下是名单。第2课点「喊出来」，念的就是这一段。
#
# fans 是粉丝列表，例如 [{"fan": "小美", "score": 140}, {"fan": "阿杰", "score": 85}]。
# opts 里可能有三项：top 是名单最多写几位（没写就是 3），extras 是句尾的词（一个列表），prefix 是句首的字。
#
# 要做的事：
#     1. 口气不是「热血」「温柔」「中二」时，改成「热血」，并在海报最后加一行提示：
#            没有「可爱」风格，已用热血代替
#        「可爱」换成传进来的口气。
#     2. 第 1 行：══ 小星 专场应援海报 ══
#     3. 第 2 行：调用 make_slogan，把句尾的词和句首的字一起传进去。
#     4. 第 3 行：—— 到场粉丝名单 ——
#     5. 往下每位粉丝一行，前面空两格，调用 format_score。只写前 top 位，不要在这里重新排序。
#     6. 打印一行核对，例如：海报核对：小星 共6行
#     7. return 整张海报，各行之间换行。
#
# 用得上的写法：
#     words = opts.get("extras") or []                  句尾的词。没传 extras 时拿到 None，or [] 把它换成空列表。
#     prefix = opts.get("prefix") or ""                 句首的字。没传时换成空字符串。
#     make_slogan(idol, style, *words, prefix=prefix)   列表前加 * 拆开传进去。
#     fans[:3]                                          列表只取前 3 项。
#
# 写对时：小美 140、阿杰 85、大熊 50 三位，make_poster("小星", fans) 得到：
#         ══ 小星 专场应援海报 ══
#         小星，冲鸭！
#         —— 到场粉丝名单 ——
#           小美 · 140 分（铁血粉）
#           阿杰 · 85 分（中坚粉）
#           大熊 · 50 分（中坚粉）
# --- 以上 ---
if style not in ["热血","温柔","中二"]:
    tip ="没有「可爱」风格，已用热血代替"
    style ="热血"
top = opts .get("tops",3)
words = opts.get("extras") or []
prefix = opts.get("prefix") or ""
slogan=make_slogan(idol, style, *words, prefix=prefix)
line.append("==="{"idol"}"专场应援海报==="):
line.append (slogan)
line.append("===到场粉丝名单===")
for fan_info in fans[:top]:
    fan_text = format_score(fan_info["fan"], fan_info["score"])
    lines.append(f"  {fan_text}")


# --- 请完成 ---
# TODO[第1课-基础] fan_to_card(fan, rank, style="热血", extras=None, prefix="")
#
# 页面上：舞台右边的每一块灯牌。灯牌上的名字、分数、圆点（星星颗数）和身份都从这里来。
#
# 要做的事：
#     1. return 一个字典，下面 7 个键一个都不能少：
#            "fan"      名字，没有就是「匿名」
#            "score"    分数，整数
#            "line"     调用 format_score(fan)
#            "stars"    星星颗数：分数 // 20，最多 5
#            "slogan"   这位粉丝的口号：make_slogan(名字, style, *extras, prefix=prefix)
#            "tag"      调用 rank_tag(rank)
#            "card"     调用 fan_card(fan, style)
#     2. return 之前打印一行，例如：卡片已生成：小美（C位）
#
# 用得上的写法：
#     extras = extras or []            extras 没有传时是 None，先换成空列表，才能在前面加 *。
#     {"fan": name, "score": score}    花括号写字典，键和值之间用冒号，几项之间用逗号。
#
# 写对时：
#     fan_to_card({"fan": "小美", "score": 140}, 1) 里，score 是 140，stars 是 5，tag 是「C位」。
# --- 以上 ---
extras = extras  or []
names = fan. got("fan" , "匿名")
score = (fans["score"])
stars =  score// 20
if stars >=5:
    stars =5
line = format_score("fan")
tag  = rank_tag("rank")
card = fan_card("fan, style")
slogan=make_slogan(names , style, *extras, prefix=prefix)
card = fan_card("fan", style)
print("卡片已生成：{小美}（{tag})")







# --- 请完成 ---
# TODO[第2课-基础] sort_board(board, by="score")
#
# 页面上：灯牌从左到右的顺序。「灯牌顺序」下拉框选哪一项，by 就是哪一个。
#
# board 是粉丝列表，例如 [{"fan": "阿杰", "score": 85}, {"fan": "小美", "score": 140}]。
#
# 要做的事：
#     by 是 "score"：按分数从高到低。
#     by 是 "star"：按星星颗数（分数 // 20）从高到低。
#     by 是 "name"：按名字字数从少到多。
#     其他：和 "score" 一样。
#     return 排好的新列表。原来的 board 不要改。
#     页面下拉框「分数高的在左」是 "score"，「星星多的在左」是 "star"，「名字短的在左」是 "name"。
#     按星星排时不用封顶，直接比 分数 // 20。
#
# 用得上的写法：
#     int(fan.get("score", 0) or 0)    拿这位粉丝的分数，没有就当 0。
#     len(fan.get("fan", ""))          名字有几个字。
#
# 写对时：
#     阿杰 85、小美 140、大熊 50，按 "score" 排，第一位是小美，原来的 board 第一位仍是阿杰。
#     打开页面有四位：小美 140、阿杰 85、大熊 50、小林 160。还没排好时，小林在最右边。
#     选「分数高的在左」以后，小林到最左边，灯牌最高，身份是 C位。全场 435，达标 4。
# --- 以上 ---
def sort_board(board, by="score"):
    new_list = board.copy()
def get_key(fan):
    if by == "score":
        return int(fan.get("score", 0) or 0)

    elif by == "name":
        return len(fan.get("fan", ""))
    else:
        return int(fan.get("score", 0) or 0)
    return new_list

# --- 请完成 ---
# TODO[第2课-进阶] top_fans(board, min_score=50)
#
# 页面上：海报左下角的「达标」，就是这里 return 的名字有几个。分数不到 50 的灯牌会变暗。
#
# 要做的事：
#     用 filter 留下分数达到 min_score 的粉丝，return 他们的名字列表。刚好 50 也算。
#
# 写对时：
#     小美 140、阿杰 85、大熊 50、路人 10，top_fans(board) 是 ['小美', '阿杰', '大熊']。
# --- 以上 ---


# --- 请完成 ---
# TODO[第2课-进阶] map_scores(board)
#
# 页面上：海报左下角的「全场」，是这里 return 的分数加起来。
#
# 要做的事：
#     用 map 把每位粉丝变成他的分数（整数），return 分数列表。
#
# 写对时：
#     打开页面的四位，map_scores 得到的四个数加起来是 435，左下角「全场」就是 435。
# --- 以上 ---


# --- 请完成 ---
# TODO[第2课-挑战] speak_board(text, save_path)
#
# 页面上：点「喊出来」，按钮旁的声波会动，能听到海报上的字。
#
# 要做的事：
#     把海报 text 交给讯飞的 tts_say 念出来，声音存到 save_path，return tts_say 的结果。
#
# 用得上的写法：
#     from iflytek_kit import tts_say                        写在文件最上面，放在 from tools 那一行的下面。
#     tts_say(text, save_path=save_path, voice="x4_yezi")    念出 text。voice 是哪一种声音，照这样写。成功时得到 True。
#
# 钥匙：工程根目录就是 app.py 所在的这个文件夹。把 .env.example 复制一份，改名为 .env，
# 填 IFLYTEK_TTS_APPID、IFLYTEK_TTS_API_KEY、IFLYTEK_TTS_API_SECRET 三行，再重新运行 app.py。
# 没填钥匙时也有一段演示声音；填好后，听到的是讯飞念出的海报。
#
# 写对时：
#     点「喊出来」，能听到「小星专场应援海报，小星，冲鸭……」。
# --- 以上 ---
