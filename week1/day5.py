# 列表 = 一排带编号的格子，按顺序装一堆东西，编号从 0 开始。比如 students[0] 是第一个学生。
#字典 = 一张标签对照表，不靠位置，靠"键"找"值"
# students = [
# {"name": "小明", "score": 85},
# {"name": "小红", "score": 92}
# ]
# print(students[0]["name"]) # 小明
# print(students[0]["score"]) # 85
# 练习5 
def get_level(score):
    if   score >= 90:
            return "优秀"
    elif score >= 80:
            return "良好"
    elif score >= 60:
            return"及格"
    else:
            return"不及格"
students = [{"name": "小明", "score": 85}, 
            {"name": "小红", "score": 92},
            {"name": "小李", "score": 78}] #小明0，小红1，小李2
target = input("请输入你的名字:")
for stu in students:
    if stu["name"] == target:
       level = get_level(stu["score"])
       print(stu["name"], stu["score"], level)
       break
else:
    print("在目录中没找到这个同学")
def average_score(stubdents):
    total = 0
    for stu in students:
      total += stu["score"]
    return total / len(stubdents)
print("平均数是：",average_score(students))
