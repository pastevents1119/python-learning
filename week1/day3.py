# #学习 1
# for + range()​——按次数循环
# for i in range(5):        # 0,1,2,3,4
#     print(i)
# for i in range(1, 6):     # 1,2,3,4,5（含头不含尾）
#     print(i)
# for i in range(1, 10, 2): # 1,3,5,7,9（步长2）
#     print(i)
#练习 1
# for i in range(2,101,2): # 2,4,6,8,10...98（步长2）
#     print(i)
#学习 2
# # while 循环——条件成立就一直跑
# n = 0
# i = 1
# while i <= 100: # while 条件循环
#     n += i     #n = n + i
#     i += 1     # i = i + 1,  赋值动作：先算右边 i + 1 得到新值，再把这个新值塞回左边的i。
#     #i -= 1    # 等于 i = i - 1
#     #i *= 2    # 等于 i = i * 2
#     #i /= 2    # 等于 i = i / 2
# print(n)
# #练习 2
# n = 0
# i = 1
# for i in range(1,101):   #range（）函数含头不含尾
#     n += i
# print(n)
# #学习 3   break / continue 
# for i in range(1,10):
#     if i == 5:
#         break # 直接结束整个循环
#     print(i)
# for i in range(1,10):
#     if i == 5 :
#         continue # 结束本次循环，继续下一次循环
#     print(i)
# 练习 3  猜数字小游戏  number数字 randonmumber随机数
import random # 调用 random（随机）模块 得用import语句调用模块
randomnumber = random.randint(1,50) # randint()函数含头又含尾
for i in range(3): # 让用户有三次机会
    number = int(input("请输入一个1-50之间的数字:")) #放在for循环里面，用户每次输入的数字都会覆盖上一次输入的数字
    if number == randomnumber:
        print("恭喜你答对了！")
        break # 直接结束本次循环
    elif number > randomnumber:
        print("你的数字大了！")       
    elif number < randomnumber:
        print("你的数字小了！")       
else: # for循环正常结束后执行的代码块,如果输入正确的数字，循环就会被break打断，就不会执行else里面的代码块
    print(f"很遗憾，你没有猜对，正确答案是{randomnumber}")
# 练习 4 9*9乘法表 双层循环
for i in range(1,10): # 外层循环
    for j in range(1,i+1): # 内层循环1到i
        print(f"{j}*{i}={i*j}",end=" ") # end="\t"（空格）或end="\t"（制表符）表示不换行，输出后加一个制表符
    print() # 内层循环结束后换行