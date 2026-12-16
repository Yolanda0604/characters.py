# -*- coding:utf-8 -*-
"""宿舍电费预警。"""

group1 = [("201", 35), ("202", 12), ("203", 8), ("204", 22)]
group2 = [("301", 19), ("302", 40), ("303", 5), ("304", 20)]


def warn(rooms):
    """余额低于 20 的宿舍，按余额从低到高打印。"""
    low = list(filter(lambda r: r[1] < 20, rooms))
    ranked = sorted(low, key=lambda r: r[1])
    for room, money in ranked:
        print(room, "余额", money)


print("—— 第一组 ——")
warn(group1)
print("—— 第二组 ——")
warn(group2)
