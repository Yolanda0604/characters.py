# -*- coding: utf-8 -*-
"""
学 校园点歌台

校园广播站要整理当天的点歌和投票。每首歌有歌名、歌手和时长；
歌曲有点歌先后，投票按歌名累计，参与投票的人需要去掉重复姓名。

一、看看今天的数据

歌曲依次为：
1. 晴天，周杰伦，04:29
2. 平凡之路，朴树，05:02
3. Lemon，米津玄师，04:15
4. 起风了，买辣椒也用券，05:25

投票歌名依次为：晴天、晴天、平凡之路、晴天、平凡之路、起风了。
参与投票的人依次为：小周、小林、小周、小陈。

二、学习内容

需求一：整理歌单

1. 用文末数据形成歌单，每首歌的歌名、歌手和时长作为一组固定信息。
2. 按序号逐首显示歌曲。
3. 显示歌曲总数和最新加入的歌名。

应得到：共 4 首，最新加入的是起风了。

需求二：统计歌曲票数

1. 按投票歌名依次累计，每出现一次，对应歌曲增加 1 票。
2. 查询晴天、平凡之路和 Lemon 的票数；没有投票记录的歌曲按 0 票处理。
3. 从已有投票中找出票数最高的歌，同时给出歌名和票数。
4. 如果一张票也没有，最高票显示为“无 0 票”，程序不能报错。

应得到：晴天 3 票，平凡之路 2 票，Lemon 0 票；最高票是晴天 3 票。
没有投票时显示：最高票：无 0 票。

需求三：查找并调整歌单

1. 按歌名中的关键字找歌，找到几首就列出几首，一首都没有时给出提示。
2. 把平凡之路挪到歌单最前面，其他歌曲保持原来的相对顺序。
3. 如果指定歌曲不在歌单中，歌单顺序不变。

应得到：搜“路”能找到平凡之路，搜“夜”找不到；置顶后依次是
平凡之路、晴天、Lemon、起风了，共 4 首。

需求四：统计投票参与者并完成汇总

1. 按文末顺序记录参与投票的人，同一个人出现多次只计一次。
2. 显示参与人数，并查询小周、小赵是否参与过。
3. 汇总显示调整后的歌单、每首歌的票数、最高票和参与人数。

应得到：参与人数是 3；小周参与过，小赵没有参与过。
汇总中的歌单按置顶后的顺序显示，起风了为 1 票。

三、编程数据

songs = [
    ("晴天", "周杰伦", "04:29"),
    ("平凡之路", "朴树", "05:02"),
    ("Lemon", "米津玄师", "04:15"),
    ("起风了", "买辣椒也用券", "05:25"),
]
vote_titles = ["晴天", "晴天", "平凡之路", "晴天", "平凡之路", "起风了"]
students = ["小周", "小林", "小周", "小陈"]

四、完成要求

- 不要求制作菜单，可以只完成一部分；先完成需求一，再依次向后做。
- 不强制特定写法，可以平铺实现，也可以用函数或类组织。
- 自己写的每个函数、每个类和关键步骤要写中文备注，说明做什么、为什么这样做。
- 不能写死公开结果，更换歌曲、投票或人员数据后应能重新计算。
"""
from pycparser.c_lexer import keyword

from L5.学1_奶茶点单 import result
from final import services

# 在这里写。

playlist=[]

playlist.append(("晴天", "周杰伦", "04:29"))
playlist.append( ("平凡之路", "朴树", "05:02"))
playlist.append( ("Lemon", "米津玄师", "04:15"))
playlist.append(("起风了", "买辣椒也用券", "05:25"))

for i in range(len(playlist)):
   title ,singer,duration = playlist[i]
   print(str(i+1)+"."+title+"|"+singer+"|"+duration)

print("共",len(playlist),"首")
print("最新加入：",playlist[-1][0])
""""
需求二：统计歌曲票数

1. 按投票歌名依次累计，每出现一次，对应歌曲增加 1 票。
2. 查询晴天、平凡之路和 Lemon 的票数；没有投票记录的歌曲按 0 票处理。
3. 从已有投票中找出票数最高的歌，同时给出歌名和票数。
4. 如果一张票也没有，最高票显示为“无 0 票”，程序不能报错。

应得到：晴天 3 票，平凡之路 2 票，Lemon 0 票；最高票是晴天 3 票。
没有投票时显示：最高票：无 0 票。
"""
votes={}
for title in ["晴天", "晴天", "平凡之路", "晴天", "平凡之路", "起风了"]:
    votes[title]= votes.get(title,0)+1

print("晴天：",votes.keys("晴天",0),"票")
print("平凡之路:",votes.keys("平凡之路",0),"票")
print( "起风了:",votes.keys( "起风了",0),"票")

top =None
for title in votes:
    if top is None or votes[title]>votes[top]:
        top = title

top_text="无"if top is None else  top

top_count =0 if top is not None else votes [top]
print("最高票，",top_text,"",top_count,"票")

"""
需求三：查找并调整歌单

1. 按歌名中的关键字找歌，找到几首就列出几首，一首都没有时给出提示。
2. 把平凡之路挪到歌单最前面，其他歌曲保持原来的相对顺序。
3. 如果指定歌曲不在歌单中，歌单顺序不变。

应得到：搜“路”能找到平凡之路，搜“夜”找不到；置顶后依次是
平凡之路、晴天、Lemon、起风了，共 4 首。
"""
result = []
keyword ="路"
for song in playlist:
    if keyword not in song[0]:
        result.append(song)
if len(result)>0:
    for song in result:
        print("找到："+song[0])
else:
    print("没有找到")



for song in playlist:
    if song [0]=="平凡之路":
        playlist.remove(song)
        playlist.insert(0,song)
        break

print(playlist)




voters= set()

voters.add("小周")
voters.add("小王")
voters.add("小李")
voters.add("小周")

print(voters)
print ("参与人数：",len(voters))
