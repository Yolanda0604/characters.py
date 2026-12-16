scores = []
while True:
    line = input("输入成绩（直接回车结束）：")
    if line == "":
        break
    scores.append(float(line))

if len(scores) == 0:
    print("没有输入任何成绩")
else:
    print(f"共 {len(scores)} 人")
    print(f"平均分 {sum(scores) / len(scores):.1f}")
    print(f"最高分 {max(scores)}")
    print(f"最低分 {min(scores)}")