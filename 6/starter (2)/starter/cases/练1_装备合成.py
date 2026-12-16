# -*- coding:utf-8 -*-
"""
装备合成
========
小件合大件。第 1 级是一块铁矿，造价 80 元。往上每一级 = 上一级造价 × 2 + 20 元手续费。
用递归算出每一级的造价。

运行后应看到：

    1 级： 80
    2 级： 180
    4 级： 780
    1 级装备造价 80
    2 级装备造价 180
    3 级装备造价 380
    4 级装备造价 780
    造价第一次超过 1000 元：第 5 级

函数清单（名字照写）：
1. craft_cost(n)
   n 是 1 时 return 80。否则 return 上一级造价 × 2 + 20，上一级造价写成 craft_cost(n - 1)。
2. craft_sheet(n)
   调用 craft_cost，return「3 级装备造价 380」这样一句。
3. first_over(limit)
   从第 1 级往上找，造价第一次超过 limit 的是第几级，return 这个级数。用 while。

要求：
1. craft_cost 必须调用自己。n 是 1 时要直接 return 80，不然会一直调用下去。
2. 先打印 1 级、2 级、4 级。再用 for 循环打印 1 到 4 级的说明。
3. 最后打印 first_over(1000) 的结果，应是第 5 级。
"""
# TODO ① 定义 craft_cost(n)：第 1 级 80，往上调用自己


# TODO ② 定义 craft_sheet(n) 和 first_over(limit)


# TODO ③ 按上面的样子打印
