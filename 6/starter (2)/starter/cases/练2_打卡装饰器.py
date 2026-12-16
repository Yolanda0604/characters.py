# -*- coding:utf-8 -*-
"""
打卡装饰器
==========
给运动记录装上打卡横幅，再记下今天运动了几次。原来的运动函数里面一个字都不改，
横幅和次数都用装饰器在外面加上。

运行后应看到：

    ★ 打卡开始 ★
    跑步 5 公里
    ★ 打卡成功 ★
    返回： 5

    ★ 打卡开始 ★
    游泳 45 分钟
    ★ 打卡成功 ★
    返回： 45

    今日第 1 次运动
    ★ 打卡开始 ★
    HIIT 燃脂 20 分钟
    ★ 打卡成功 ★
    返回： 20
    今日第 2 次运动
    ★ 打卡开始 ★
    HIIT 燃脂 15 分钟
    ★ 打卡成功 ★
    返回： 15

装饰器清单（名字照写）：
1. check_in(func)
   里面的 wrapper 先打印「★ 打卡开始 ★」，再调用原函数，再打印「★ 打卡成功 ★」。
   原函数的参数用 *args, **kwargs 原样转交。原函数的返回值要 return 出去。
2. count(func)
   在外层写 times = 0。wrapper 里用 nonlocal times，每调用一次加 1，
   打印「今日第 1 次运动」，再调用原函数，把返回值 return 出去。

三个运动函数照下面写，再给它们装上装饰器：

    def run(km):
        print("跑步", km, "公里")
        return km

    def swim(minutes=30):
        print("游泳", minutes, "分钟")
        return minutes

    def hiit(minutes):
        print("HIIT 燃脂", minutes, "分钟")
        return minutes

要求：
1. run 和 swim 上面写 @check_in。
2. hiit 上面写两行：先 @count，再 @check_in。count 只装在 hiit 上，跑步和游泳不算次数，
   所以 HIIT 第一次才打出「今日第 1 次运动」。
3. 主程序写 print("返回：", run(5))、print("返回：", swim(45))、print("返回：", hiit(20))、print("返回：", hiit(15))。
   前两组后面各空一行。
4. 注意：wrapper 忘了 return，「返回：」后面会变成 None。
"""
# TODO ① 定义装饰器 check_in


# TODO ② 定义装饰器 count：外层 times，wrapper 里 nonlocal


# TODO ③ 写 run、swim、hiit 并装上装饰器，按样例调用
