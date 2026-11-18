# -*- coding:utf-8 -*-
"""装备合成。"""


def craft_cost(n):
    """第 1 级 80。往上每一级 = 上一级 × 2 + 20。"""
    if n == 1:
        return 80
    return craft_cost(n - 1) * 2 + 20


def craft_sheet(n):
    """一行造价说明。调用 craft_cost。"""
    return str(n) + " 级装备造价 " + str(craft_cost(n))


def first_over(limit):
    """造价第一次超过 limit 的是第几级。"""
    level = 1
    while craft_cost(level) <= limit:
        level = level + 1
    return level


print("1 级：", craft_cost(1))
print("2 级：", craft_cost(2))
print("4 级：", craft_cost(4))
for n in range(1, 5):
    print(craft_sheet(n))
print("造价第一次超过 1000 元：第 " + str(first_over(1000)) + " 级")
