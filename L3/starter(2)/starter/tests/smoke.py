# -*- coding:utf-8 -*-
"""第2课自查：战力、段位、标签、对战预测。在起步包这一层运行本文件。"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import services

fails = []


def check(name, cond, detail=""):
    print(("✅" if cond else "❌"), name, detail)
    if not cond:
        fails.append(name)


# 1. calc_power：加权公式 + 取整
check("calc_power 基础值", services.calc_power(100, 100, 100) == 100)
check("calc_power 加权", services.calc_power(90, 60, 800) == 36 + 18 + 240)
check("calc_power 取整", isinstance(services.calc_power(85, 77, 666), int))

# 2. tier_of：六个段位边界
for pw, t in [(95, "王者"), (90, "王者"), (82, "宗师"), (71, "大师"),
              (60, "钻石"), (55, "铂金"), (12, "青铜"), (0, "青铜")]:
    check(f"tier_of({pw})={t}", services.tier_of(pw) == t)

# 3. tag_of：三种标签 + 六边形战士
check("绝活哥", services.tag_of({"mastery": 850}) == ["🏆绝活哥"])
check("输出机器", services.tag_of({"atk": 95}) == ["⚔️输出机器"])
check("铁壁", services.tag_of({"defense": 92}) == ["🛡铁壁"])
check("六边形战士", services.tag_of({"mastery": 900, "atk": 99, "defense": 99}) == ["🌟六边形战士"])
check("无标签", services.tag_of({"mastery": 100, "atk": 50, "defense": 50}) == [])

# 4. battle_compare：三种情况的文案
a = {"name": "武器大师", "atk": 100, "defense": 95, "mastery": 900}   # 战力 ~147
b = {"name": "盖伦", "atk": 60, "defense": 70, "mastery": 100}        # 战力 ~75
c = {"name": "剑豪", "atk": 62, "defense": 68, "mastery": 100}        # 与盖伦接近
r = services.battle_compare(a, b)
check("碾压局", isinstance(r, dict) and "碾压" in r["text"] and r["diff"] >= 30, r.get("text") if isinstance(r, dict) else "")
r = services.battle_compare(b, a)
check("被碾压", isinstance(r, dict) and "打不过" in r["text"] and r["diff"] <= -30)
r = services.battle_compare(b, c)
check("五五开", isinstance(r, dict) and "五五开" in r["text"] and abs(r["diff"]) < 30)
check("battle 返回战力", isinstance(r, dict) and "pa" in r and "pb" in r)

# 5. 联动：录入高熟练英雄 → 卡片自动带标签、段位正确
h = services.build_hero({"name": "测试", "position": "打野", "atk": "95", "defense": "95", "mastery": "900"})
card = services.hero_to_card(h)
check("联动-六边形上卡", card["tags"] == ["🌟六边形战士"])
check("联动-段位上卡", card["tier"] == "王者", f"实际:{card['tier']} 战力:{card['power']}")

# 6. ban_pick：挑战档开放，返回字符串即可
check("ban_pick 返回 str", isinstance(services.ban_pick(h, [h]), str))

# 对照：match 版（不是必过项）。写完 calc_power 才会对照。
try:
    import extras_match
    m = extras_match.battle_compare_match(a, b)
    i = services.battle_compare(a, b)
    if isinstance(m, dict) and isinstance(i, dict):
        same = m["pa"] == i["pa"] and m["pb"] == i["pb"] and m["diff"] == i["diff"]
        print("match 版：战力、差值和 if 版%s（句子可以不一样）" % ("一致" if same else "不一致，再看一眼"))
        print("   match 版文案：", m["text"])
        v = extras_match.hero_verdict({"name": "武器大师", "position": "战士",
                                       "atk": 100, "defense": 95, "mastery": 900})
        print("   match 版位置判定：", v)
    else:
        print("match 版先跳过：calc_power 还没写完，正常。")
except SyntaxError:
    print("match 版先跳过：本机 Python 低于 3.10。")
except Exception as e:
    print("match 版先跳过：", e)

print()
if fails:
    print("未通过：", fails)
    sys.exit(1)
print("第2课自查通过")
