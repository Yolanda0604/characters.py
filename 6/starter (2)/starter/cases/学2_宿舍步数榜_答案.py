# -*- coding:utf-8 -*-
"""宿舍步数榜。"""

dorm = [
    {"name": "阿宁", "steps": 8600},
    {"name": "小周", "steps": 12400},
    {"name": "大川", "steps": 5300},
    {"name": "老陈", "steps": 10000},
]


def by_steps(person):
    """排序时比的东西：这个人的步数。"""
    return person["steps"]


def rank(board, key):
    """按传进来的 key 函数从高到低排，得到新列表。"""
    return sorted(board, key=key, reverse=True)


def passed_names(board, goal=10000):
    """留下步数达到 goal 的人的名字。"""
    names = []
    for person in filter(lambda p: p["steps"] >= goal, board):
        names.append(person["name"])
    return names


def km_list(board):
    """每个人的步数折成公里，一步按 0.7 米。"""
    to_km = lambda p: round(p["steps"] * 0.7 / 1000, 1)
    return list(map(to_km, board))


print("═" * 3 + " 宿舍步数榜 " + "═" * 3)
ranked = rank(dorm, by_steps)
for i in range(len(ranked)):
    person = ranked[i]
    line = "第" + str(i + 1) + "名 " + person["name"]
    line = line + " " + str(person["steps"]) + " 步"
    if i == 0:
        line = line + " ★"
    print(line)
print("达标 10000 步：", passed_names(dorm))
print("折合公里：", km_list(dorm))
