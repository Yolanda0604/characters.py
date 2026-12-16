# -*- coding:utf-8 -*-
"""
外卖凑单
========
宿舍拼外卖。每单几样菜不一定，有时有券，最后几个人平摊。写三个函数把账算明白。

运行后应看到：

    —— 第一单 ——
    共 3 样菜
    用券： 0 元
    实付： 30 元
    4 人分：每人 7 元，零头 2 元
    —— 第二单 ——
    共 4 样菜
    用券： 10 元
    实付： 51 元
    3 人分：每人 17 元，零头 0 元

第一单：黄焖鸡 22、米饭 3、饮料 5，没有券，4 人分。
第二单：炸鸡 35、薯条 12、可乐 6、蛋挞 8，用 10 元券，3 人分。

函数清单（名字照写）：
1. order_total(*prices, coupon=0)
   几样菜加起来，再减掉券，return 实付。实付不要低于 0。
2. split_bill(pay, people)
   一次 return 两个数：每人多少（pay // people）、零头多少（pay % people）。
3. print_bill(title, *prices, coupon=0, people=1)
   实付调用 order_total，分摊调用 split_bill。打印上面那样五行。

要求：
1. coupon 和 people 写在 *prices 后面，调用时只能写成 coupon=10、people=3 这样按名字传。
2. print_bill 里不要自己再把菜价加一遍，调用 order_total。券按名字转过去：order_total(*prices, coupon=coupon)。
3. split_bill return 两个数，调用处写成 each, rest = split_bill(pay, people)。
4. 菜的样数用 len(prices)。
"""
# TODO ① 定义 order_total 和 split_bill


# TODO ② 定义 print_bill，调用上面两个函数，打印五行


# TODO ③ 打印两单
