# -*- coding:utf-8 -*-
dorm = [
    {"name": "阿宁", "steps": 8600},
    {"name": "小周", "steps": 12400},
    {"name": "大川", "steps": 5300},
    {"name": "老陈", "steps": 10000},
]

by_steps = lambda person: person["steps"]

print(sorted(dorm, key=by_steps, reverse=True))
