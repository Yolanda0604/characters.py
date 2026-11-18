# -*- coding:utf-8 -*-
"""漫展预算。"""


def ticket_cost(days=1):
    """门票：两日联票 150，其他按每天 80。"""
    if days == 2:
        return 150
    return 80 * days


def cos_cost(*items):
    """装备：给几样加几样。"""
    total = 0
    for price in items:
        total = total + price
    return total


def travel_cost(km):
    """路费：每公里 0.5 元，去掉小数。"""
    return int(km * 0.5)


def total_budget(days, km, *gear):
    """整张预算单。调用上面三个函数。"""
    ticket = ticket_cost(days)
    gear_pay = cos_cost(*gear)
    travel = travel_cost(km)
    bill = "════ 漫展预算单 ════\n"
    bill = bill + "门票：" + str(ticket) + " 元\n"
    bill = bill + "装备：" + str(gear_pay) + " 元\n"
    bill = bill + "路费：" + str(travel) + " 元\n"
    bill = bill + "总计：" + str(ticket + gear_pay + travel) + " 元"
    return bill


print(total_budget(2, 300, 450, 120, 60))
print()
print(total_budget(1, 100, 80))
