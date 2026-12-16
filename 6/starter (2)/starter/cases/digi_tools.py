# -*- coding:utf-8 -*-
"""
数码小工具。
学1 电量管家要从这个文件里拿函数。这个文件不要改。
"""


def charge_times(powerbank, phone):
    """充电宝能给手机充几次。10000 毫安时的充电宝，实际能用 6000。"""
    return int(powerbank * 0.6 / phone)


def download_minutes(size_mb, speed):
    """按网速算下载要几分钟。speed 是每秒多少 MB，保留一位小数。"""
    return round(size_mb / speed / 60, 1)


def battery_badge(left):
    """按剩余电量给一个状态。"""
    if left >= 50:
        return "电量健康"
    if left >= 20:
        return "有点焦虑"
    return "找充电宝！"
