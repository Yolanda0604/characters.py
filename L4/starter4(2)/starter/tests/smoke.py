# -*- coding:utf-8 -*-
"""第3课自查：排序、胜率、皇冠、播报、抽奖。在起步包这一层运行本文件。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import services

fails = []


def check(name, cond, detail=""):
    print(("✅" if cond else "❌"), name, detail)
    if not cond:
        fails.append(name)


# 1. win_rate：正常 / 0 场 / 缺字段
check("win_rate 正常", services.win_rate({"wins": 32, "games": 41}) == 78)
check("win_rate 0 场", services.win_rate({"wins": 0, "games": 0}) == 0)
check("win_rate 缺字段", services.win_rate({}) == 0)

# 2. rank_heroes：降序 + MVP 只给第一名 + 卡片带胜率
hs = [
    {"name": "甲", "atk": 50, "defense": 50, "mastery": 50},
    {"name": "乙", "atk": 100, "defense": 100, "mastery": 100},
    {"name": "丙", "atk": 70, "defense": 70, "mastery": 70},
]
cards = services.rank_heroes(hs)
check("rank 降序", [c["name"] for c in cards] == ["乙", "丙", "甲"])
check("rank MVP 唯一", [c["mvp"] for c in cards] == [True, False, False])
check("rank 卡片带胜率字段", "rate" in cards[0])
check("rank 空榜单", services.rank_heroes([]) == [])

# 3. is_mvp
check("is_mvp 最高", services.is_mvp(100, 100) is True)
check("is_mvp 非最高", services.is_mvp(90, 100) is False)
check("is_mvp 全 0", services.is_mvp(0, 0) is False)

# 4. speak_board：前三点名 + 落榜鼓励 + 空榜单
t = services.speak_board(cards)
check("播报前三名", t.startswith("本周峡谷英雄榜！第一名 乙") and "第二名 丙" in t and "第三名 甲" in t, t[:50])
t4 = services.speak_board(cards + [{"name": "丁"}])
check("播报落榜鼓励", "加油" in services.speak_board(services.rank_heroes(hs + [{"name": "丁", "atk": 1, "defense": 1, "mastery": 1}])))
check("播报空榜单", services.speak_board([]) is None)
t2 = services.speak_board(cards[:2])
check("播报不足三人", "第一名" in t2 and "第三名" not in t2)

# 5. lucky_draw：保底 + 数量
for _ in range(20):
    r = services.lucky_draw(10)
    if len(r["results"]) != 10 or r["ssr"] != r["results"].count("SSR"):
        check("lucky_draw 结构", False, str(r))
        break
else:
    check("lucky_draw 结构", True)
r = services.lucky_draw(10)
check("lucky_draw 保底必中", r["ssr"] >= 1, f"结果:{r['results']}")

# 6. season_sim：结构 + 轮数
s = services.season_sim(12)
check("season 轮数", len(s["points"]) == 12)
check("season 字段", "best_streak" in s and "final" in s)

print()
if fails:
    print("未通过：", fails)
    sys.exit(1)
print("第3课自查通过")
