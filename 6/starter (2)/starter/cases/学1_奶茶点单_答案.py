# -*- coding:utf-8 -*-
"""奶茶点单。"""


def make_cup(drink, size="中杯", sugar="七分糖"):
    """拼出一杯奶茶的写法。"""
    return size + " " + sugar + " " + drink


def cup_price(size="中杯"):
    """按杯型给价钱。"""
    if size == "小杯":
        return 12
    elif size == "大杯":
        return 18
    elif size == "超大杯":
        return 21
    return 15


def call_number(no):
    """叫号，在屏幕上打出取餐号。"""
    print("请 " + str(no) + " 号取餐")


drink = input("第4杯喝什么：")
size = input("杯型（直接回车就是中杯）：")

if size == "":
    cup4 = make_cup(drink)
    price4 = cup_price()
else:
    cup4 = make_cup(drink, size)
    price4 = cup_price(size)

cup1 = make_cup("珍珠奶茶")
cup2 = make_cup("杨枝甘露", "超大杯")
cup3 = make_cup("生椰拿铁", "小杯", "三分糖")

print()
print("═" * 6 + " 奶茶点单 " + "═" * 6)
print("1.", cup1, cup_price(), "元")
print("2.", cup2, cup_price("超大杯"), "元")
print("3.", cup3, cup_price("小杯"), "元")
print("4.", cup4, price4, "元")
total = cup_price() + cup_price("超大杯") + cup_price("小杯") + price4
print("合计：" + str(total) + " 元")

result = call_number(12)
print("call_number 的返回值：", result)
