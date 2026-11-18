# -*- coding:utf-8 -*-
"""
漫展预算
========
五一去外地逛漫展。门票、装备、路费各写一个函数，最后由 total_budget 调用它们，return 整张预算单。

运行后应看到：

    ════ 漫展预算单 ════
    门票：150 元
    装备：630 元
    路费：150 元
    总计：930 元

    ════ 漫展预算单 ════
    门票：80 元
    装备：80 元
    路费：50 元
    总计：210 元

第一张：玩两天，路程 300 公里，装备 450、120、60。
第二张：玩一天，路程 100 公里，装备 80。

函数清单（名字照写）：
1. ticket_cost(days=1)        两日联票 150 元。其他天数按每天 80 元。
2. cos_cost(*items)           装备给几样加几样，return 总数。
3. travel_cost(km)            每公里 0.5 元，用 int 去掉小数。
4. total_budget(days, km, *gear)
   调用上面三个函数，return 整张预算单字符串。五行之间用 "\n" 换行。

要求：
1. ticket_cost 的天数写成默认参数 days=1，ticket_cost() 就是一天的门票。
2. total_budget 里不要把三个公式再写一遍，必须调用前三个函数。
3. 装备价钱传给 cos_cost 时写成 cos_cost(*gear)，把收进来的价钱再拆开传过去。
4. 两张预算单之间空一行。
"""
# TODO ① 定义 ticket_cost、cos_cost、travel_cost


# TODO ② 定义 total_budget，调用上面三个函数，return 整张预算单


# TODO ③ 打印两张预算单
