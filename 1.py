print('Hello World')import pandas as pd
import json

# ========== 1.读取数据 & 清洗 ==========
df = pd.read_excel("旅游景点数据集.xlsx")
# 删除全空行
df = df.dropna(how="all")
# 关键字段剔除空值
df = df.dropna(subset=["省份", "城市", "景区名称", "景区等级", "热度", "游客评分", "评论量", "收费类型", "标签"])

# 简单异常过滤
df = df[(df["热度"] >= 0) & (df["热度"] <= 100)]
df = df[(df["游客评分"] >= 0) & (df["游客评分"] <= 10)]
df = df[df["评论量"] >= 0]

# ========== 2.聚合各个图表数据 ==========
# ①核心指标
total_sight = len(df)
city_count = df["城市"].nunique()
count_5a = len(df[df["景区等级"] == "5A"])
avg_hot = round(df["热度"].mean(), 2)
core_indicator = {
    "total_sight": total_sight,
    "city_count": city_count,
    "count_5a": count_5a,
    "avg_hot": avg_hot
}

# ②全国省份热力地图数据
map_data = df.groupby("省份")["景区名称"].count().reset_index()
map_list = []
for _, row in map_data.iterrows():
    map_list.append({"name": row["省份"], "value": int(row["景区名称"])})

# ③城市景区数量TOP10
city_top10 = df.groupby("城市")["景区名称"].count().sort_values(ascending=False).head(10)
city_top10_list = [{"name":k,"value":int(v)} for k,v in city_top10.items()]

# ④评论量TOP10景区
comment_top10 = df.sort_values("评论量", ascending=False).head(10)[["景区名称","评论量"]]
comment_top10_list = [{"name":row["景区名称"],"value":int(row["评论量"])} for _,row in comment_top10.iterrows()]

# ⑤热度评分分布（区间分段）
bins_hot = [0,20,40,60,80,100]
labels_hot = ["0-20","20-40","40-60","60-80","80-100"]
df["热度区间"] = pd.cut(df["热度"], bins=bins_hot, labels=labels_hot)
hot_dist = df.groupby("热度区间").size()
hot_dist_list = [{"name":k,"value":int(v)} for k,v in hot_dist.items()]

# ⑥游客评分分布
bins_score = [0,2,4,6,8,10]
labels_score = ["0-2","2-4","4-6","6-8","8-10"]
df["评分区间"] = pd.cut(df["游客评分"], bins=bins_score, labels=labels_score)
score_dist = df.groupby("评分区间").size()
score_dist_list = [{"name":k,"value":int(v)} for k,v in score_dist.items()]

# ⑦景区等级环形图 5A/4A
level_data = df[df["景区等级"].isin(["5A","4A"])].groupby("景区等级").size()
level_list = [{"name":k,"value":int(v)} for k,v in level_data.items()]

# ⑧免费收费占比
fee_data = df.groupby("收费类型").size()
fee_list = [{"name":k,"value":int(v)} for k,v in fee_data.items()]

# ⑨标签词云，拆分多标签（假设标签用英文逗号分隔）
word_dict = {}
for tag_str in df["标签"]:
    tags = str(tag_str).split(",")
    for tag in tags:
        tag = tag.strip()
        if tag:
            word_dict[tag] = word_dict.get(tag, 0) + 1
wordcloud_list = [{"name":k,"value":v} for k,v in word_dict.items()]

# ========== 组装全部数据 ==========
all_data = {
    "coreIndicator": core_indicator,
    "mapData": map_list,
    "cityTop10": city_top10_list,
    "commentTop10": comment_top10_list,
    "hotDist": hot_dist_list,
    "scoreDist": score_dist_list,
    "levelRing": level_list,
    "feePie": fee_list,
    "wordCloud": wordcloud_list
}

# 输出json
json_str = json.dumps(all_data, ensure_ascii=False, indent=2)
print(json_str)

# 导出为js文件，直接vue引入
with open("./src/assets/sight_data.js", "w", encoding="utf-8") as f:
    f.write(f"export const sightData = {json_str}")
