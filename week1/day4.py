# # 盒子 函数 乘法表，打几传几
# def print_number(n):  #def = define，定义一个盒子，盒子里的内容就是函数体，n是参数，调用函数时传入的值就是实参
#    for i in range(1,n+1):
#       for j in range(1,i+1):
#          print(f"{j}*{i}={i*j}",end="\t")
#       print()
# print_number(8)
# print_number(5)
#猜数字
import random # 调用 random（随机）模块 得用import语句调用模块

def guess_number(n):
    randomnumber = random.randint(1,50) # randint()函数含头又含尾
    for i in range(n): 
        number = int(input("请输入一个1-50之间的数字:")) 
        if number > randomnumber:
          print("你的数字大了！")
        elif number < randomnumber:
          print("你的数字小了！")        
        else:  #  上面俩都不成立 = 猜对了
           print("恭喜你答对了！")
           break # 直接结束本次循环
    else: # for循环正常结束后执行的代码块,如果输入正确的数字，循环就会被break打断，就不会执行else里面的代码块
        print(f"很遗憾，你没有猜对，正确答案是{randomnumber}")

guess_number(3) # 调用函数，传入参数3，表示用户有三次机会
    