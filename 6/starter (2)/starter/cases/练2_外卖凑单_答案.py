# -*- coding:utf-8 -*-
"""外卖凑单。"""


def order_total(*prices, coupon=0):
    """几样菜加起来，再减券。实付不低于 0。"""
    total = 0
    for price in prices:
        total = total + price
    pay = total - coupon
    if pay < 0:
        pay = 0
    return pay


def split_bill(pay, people):
    """几个人分：每人多少，零头多少。"""
    return pay // people, pay % people


def print_bill(title, *prices, coupon=0, people=1):
    """打印一单。实付调用 order_total，分摊调用 split_bill。"""
    pay = order_total(*prices, coupon=coupon)
    each, rest = split_bill(pay, people)
    print("—— " + title + " ——")
    print("共", len(prices), "样菜")
    print("用券：", coupon, "元")
    print("实付：", pay, "元")
    line = str(people) + " 人分：每人 " + str(each) + " 元"
    print(line + "，零头 " + str(rest) + " 元")


print_bill("第一单", 22, 3, 5, people=4)
print_bill("第二单", 35, 12, 6, 8, coupon=10, people=3)
