# -*- coding:utf-8 -*-
"""晚会报幕词。"""


def opening(people):
    """开幕词：每排坐 20 人，算坐满几排、还剩几人。"""
    rows = people // 20
    rest = people % 20
    text = "晚会现在开始。到场 " + str(people) + " 人，坐满 " + str(rows) + " 排，"
    return text + "还剩 " + str(rest) + " 人坐第 " + str(rows + 1) + " 排。"


def next_show(name, minutes):
    """下一个节目：一场晚会 90 分钟，算还剩多少。"""
    left = 90 - minutes
    return "下一个节目：" + name + "，时长 " + str(minutes) + " 分钟。晚会还剩 " + str(left) + " 分钟。"


print(opening(45))
print(next_show("合唱", 12))
print(opening(20))
print(next_show("朗诵", 30))
