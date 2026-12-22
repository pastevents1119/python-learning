# day6 strip()：去掉字符串首尾的空白（空格、换行等），中间的不动
# def get_level(score):
#     if   score >= 90:
#             return "优秀"
#     elif score >= 80:
#             return "良好"
#     elif score >= 60:
#             return"及格"
#     else:
#             return"不及格"
# students = [{"name": "小明", "score": 85}, 
#             {"name": "小红", "score": 92},
#             {"name": "小李", "score": 78}] #小明0，小红1，小李2
# target = input("请输入你的名字:").strip() #.strip() 干的活只有一件：把字符串开头和结尾的空白（空格、换行）删掉
# for stu in students:
#     if stu["name"] == target:
#        level = get_level(stu["score"])
#        print(stu["name"], stu["score"], level)
#        break
# else:
#     print("在目录中没找到这个同学")
# def average_score(stubdents):
#     total = 0
#     for stu in students:
#       total += stu["score"]
#     return total / len(stubdents)
# print("平均数是：",average_score(students))
# day6 split()：按你指定的分隔符，把一个字符串切成列表
def get_level(score):
     if   score >= 90:
             return "优秀"
     elif score >= 80:
             return "良好"
     elif score >= 60:
             return"及格"
     else:
             return"不及格"
line = "85,92,78"
parts = line.split(",") #parts 按照split(“，”)中“，”来进行分隔得出 85 92 78 这三个值
scores = []  #创造空表
for p in parts: #把parts 分隔出来的值，转化定义成p
       scores.append(int(p)) #append 是列表的方法，意思是"往末尾追加一个元素"，在scores这个空表中加入 85 92 78 三个值
for s in scores:  #scores这个空表已经有了三个值85，92，78，转化为s
       level = get_level(s) #level 调用 get_level内设置的等级划分优秀，良好，及格。当s值等于85则显示良好
       print(s,level) #打印s值，以及等级
avg = sum(scores) / len(scores) #sum() 是 Python 内置函数，把列表里的数字全加起来；len() 是元素个数；/ 除于得小数，所以 255 / 3 = 85.0
print("平均分：",avg)
