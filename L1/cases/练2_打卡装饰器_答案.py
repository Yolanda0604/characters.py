# -*- coding:utf-8 -*-
"""打卡装饰器。"""


def check_in(func):
    """在运动前后各打一行横幅。"""
    def wrapper(*args, **kwargs):
        print("★ 打卡开始 ★")
        result = func(*args, **kwargs)
        print("★ 打卡成功 ★")
        return result
    return wrapper


def count(func):
    """记下今天一共运动了几次。"""
    times = 0

    def wrapper(*args, **kwargs):
        nonlocal times
        times = times + 1
        print("今日第", times, "次运动")
        return func(*args, **kwargs)
    return wrapper


@check_in
def run(km):
    print("跑步", km, "公里")
    return km


@check_in
def swim(minutes=30):
    print("游泳", minutes, "分钟")
    return minutes


@count
@check_in
def hiit(minutes):
    print("HIIT 燃脂", minutes, "分钟")
    return minutes


print("返回：", run(5))
print()
print("返回：", swim(45))
print()
print("返回：", hiit(20))
print("返回：", hiit(15))
