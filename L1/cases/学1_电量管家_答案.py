# -*- coding:utf-8 -*-
"""电量管家。"""
import digi_tools
from digi_tools import download_minutes
import digi_tools as dt

checks = 0


def check_battery(left):
    """查一次电量。每查一次，全局的 checks 加 1。"""
    global checks
    checks = checks + 1
    badge = dt.battery_badge(left)
    text = "第 " + str(checks) + " 次查电量："
    print(text + "剩 " + str(left) + "%，" + badge)


print("充电宝能充几次：", digi_tools.charge_times(10000, 4000))
print("2GB 更新包要下几分钟：", download_minutes(2048, 10))
check_battery(80)
check_battery(35)
check_battery(15)
print("一共查了 " + str(checks) + " 次")
