# -*- coding:utf-8 -*-
"""第1课自查：录入校验 → 卡片生成 → 首开引导 → 签名。在起步包这一层运行本文件。"""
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


def capture(fn, *args, **kw):
    """运行 fn 并捕获它的控制台打印，返回 (返回值, 打印文本)"""
    old = sys.stdout
    sys.stdout = buf = io.StringIO()
    try:
        ret = fn(*args, **kw)
    finally:
        sys.stdout = old
    return ret, buf.getvalue()


# 1. build_hero：类型正确 + 去空格 + 核对打印
h, out = capture(services.build_hero, {"name": " 亚索 ", "position": "中单",
                                       "atk": "92", "defense": "60", "mastery": "850"})
check("build_hero 去空格", h["name"] == "亚索")
check("build_hero int 转换", h["atk"] == 92 and isinstance(h["atk"], int))
check("build_hero 防御是整数", h["defense"] == 60)
check("build_hero 核对打印", "录入校验" in out and "92" in out, f"打印:{out.strip()[:40]}")

# 2. hero_to_card：字段齐全 + 两处打印
c, out = capture(services.hero_to_card, h)
for k in ["name", "position", "welcome", "power", "tier", "mvp", "tags", "sign"]:
    check(f"hero_to_card 含字段 {k}", k in c)
check("hero_to_card 欢迎语拼接", c["welcome"] == "欢迎来到峡谷，亚索！")
check("hero_to_card 欢迎语打印", "欢迎来到峡谷，亚索！" in out)
check("hero_to_card 生成打印", "卡片已生成" in out, f"打印:{out.strip()[:60]}")

# 3. console_seed：模拟控制台输入，走完整录入流程
old_stdin = sys.stdin
sys.stdin = io.StringIO("盖伦\n上单\n80\n90\n0\n")
hero, out = capture(services.console_seed)
sys.stdin = old_stdin
check("console_seed 返回英雄字典", isinstance(hero, dict) and hero.get("name") == "盖伦",
      f"实际:{hero if isinstance(hero, dict) else type(hero)}")
check("console_seed 熟练度是 0", isinstance(hero, dict) and hero.get("mastery") == 0)
check("console_seed 流程打印", "录入校验" in out and "卡片已生成" in out)

# 4. sign_card：默认返回字符串（挑战档开放）
check("sign_card 返回 str", isinstance(services.sign_card(h), str))

print()
if fails:
    print("未通过：", fails)
    sys.exit(1)
print("第1课自查通过")
