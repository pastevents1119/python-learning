#  if,elif,else 条件判断语句
# if 条件1： ，成立等于这个     input() 函数可以获取用户输入的内容，默认是字符串类型
# elif 条件2： ，成立等于这个
# else ，条件都不成立等于这个
score = int(input("请输入你的成绩："))
print(f"你的成绩是:{score}")
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("你还需要努力")

# # 运算符与条件判断 "BMI 判断"   函数：and（且）、or（或）、not（非） round()保留几位小数点
height = float(input("请输入你的身高（米）："))
weight = float(input("请输入你的体重（公斤）："))
bmi = weight / (height ** 2)
# bmi = round(bmi, 1)  # round()保留一位小数
print(f"你的bmi指数为:{bmi:.1f}") #同样意思保留一位小数
if bmi < 18.5:
    print("属于偏瘦")
elif bmi >= 18.5 and bmi < 24: #第二种写法 elif 18.5 <= bmi < 24:  可以省去and
    print("属于正常")
elif 24<= bmi < 28:
    print("属于偏胖")
else:
    print("属于肥胖")
# def bmi_judge(bmi):
#     if bmi < 18.5:
#         return "属于偏瘦"
#     elif 18.5 <= bmi < 24: #第二种写法 elif 18.5 <= bmi < 24:  可以省去and
#         return "属于正常"
#     elif 24 <= bmi < 28:
#         return "属于偏胖"
#     else:
#         return "属于肥胖"
# result = bmi_judge(22)
# print(result)