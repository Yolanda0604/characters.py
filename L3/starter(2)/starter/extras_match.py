# -*- coding:utf-8 -*-
"""
对战预测的 match 写法。不用改这个文件。作业和练习仍写 if。
需要 Python 3.10 及以上。版本不够时，页面上的 if 版还能用。
页面「match 版」和你写的 if 版对照着看：同一场对战，两种写法。
"""
from services import calc_power


def battle_compare_match(a, b):
    """match 版对战预测。输入、输出结构和 battle_compare 相同。

    页面落点：对战预测区「match 版」。
    """
    pa = calc_power(a.get("atk", 0), a.get("defense", 0), a.get("mastery", 0))
    pb = calc_power(b.get("atk", 0), b.get("defense", 0), b.get("mastery", 0))
    if not isinstance(pa, (int, float)) or not isinstance(pb, (int, float)):
        return None                      # calc_power 还没写完时先返回空
    diff = pa - pb
    match diff:
        case d if d >= 30:               # 守卫：是数字，还得够大
            text = "碾压局！%s 领先 %d 点，%s 这波建议避战。" % (a["name"], d, b["name"])
        case d if d <= -30:
            text = "危险了！%s 落后 %d 点，这波打不过 %s。" % (a["name"], -d, b["name"])
        case _:                          # 兜底：剩下的全是五五开
            text = "五五开！%s 和 %s 只差 %d 点，全看操作。" % (a["name"], b["name"], abs(diff))
    return {"pa": pa, "pb": pb, "diff": diff, "text": text}


def hero_verdict(hero):
    """彩蛋②：序列模式 + 守卫（课堂投屏演示用，不接页面、不进任务）。

    把 [位置, 战力] 这个列表"拆开"来匹配——if 版得写一串下标和条件，
    match 一眼看清每种组合该说什么。
    """
    power = calc_power(hero.get("atk", 0), hero.get("defense", 0), hero.get("mastery", 0))
    if not isinstance(power, (int, float)):
        return None
    info = [hero.get("position", "全位置"), power]
    match info:
        case ["战士", p] if p >= 80:
            return "%s：高战力战士，前排能抗能打，开团核心！" % hero["name"]
        case ["战士", _]:
            return "%s：战士还在发育，先稳住别浪。" % hero["name"]
        case [pos, p] if p >= 90:
            return "%s：%s 位战力破 90，妥妥的大腿。" % (hero["name"], pos)
        case [_, p] if p < 50:
            return "%s：战力还没过 50，多刷熟练度再来。" % hero["name"]
        case _:
            return "%s：中规中矩，看临场发挥。" % hero["name"]
