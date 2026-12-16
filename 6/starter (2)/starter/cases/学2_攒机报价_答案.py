# -*- coding:utf-8 -*-
"""攒机报价。"""


def rgb_tax(style="低调"):
    """灯效加价。拉满加 300，其他不加。"""
    if style == "拉满":
        return 300
    return 0


def part_total(*prices):
    """几样配件加起来。"""
    total = 0
    for price in prices:
        total = total + price
    return total


def build_quote(cpu, gpu, *others, **opts):
    """一台电脑的总价。"""
    total = cpu + gpu + part_total(*others)
    total = total + rgb_tax(opts.get("style", "低调"))
    total = total + opts.get("ship", 0)
    return total


def monthly(total, months=12):
    """分期，每期多少钱，保留一位小数。"""
    return round(total / months, 1)


def quote_line(name, total, months=12):
    """报价单上的一行。"""
    each = monthly(total, months)
    text = name + "：" + str(total) + " 元"
    return text + "，分 " + str(months) + " 期每期 " + str(each) + " 元"


cart = [400, 300, 200]
extra = {"style": "拉满", "ship": 20}

plain = build_quote(1200, 2500)
full = build_quote(1200, 2500, style="拉满")
more = build_quote(1200, 2500, *cart, **extra)

print("═" * 4 + " 攒机报价单 " + "═" * 4)
print(quote_line("低调方案", plain))
print(quote_line("拉满方案", full))
print(quote_line("加配件方案", more, months=24))
print("配件小计：" + str(part_total(*cart)) + " 元")
