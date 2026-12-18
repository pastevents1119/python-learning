"""第 1 周：Python 基础语法 —— 从这里开始"""

# 1. 变量与输出
name = "pastevents1119"
print("你好，", name)

# 2. 循环
for i in range(6):
    print("第", i + 1, "天，开工！")

# 3. 函数
def add(a, b):
    return a + b

print("2 + 3 =", add(2, 3))

# n1 = 20.7         一个变量只能存储一个值，n1存储了20.7这个浮点数flost
# n2 = 50       单个变量
# n1,n2 = 20.7, 50              多个变量
#变量能用中文
播放量,下个月播放量 = 20.7, 50
print("第一月的总播放量：", 播放量+下个月播放量)
print("第二月的总播放量：",播放量+下个月播放量*2)
#变量能直接转换
a = 100 
b = 200 
c = 300
a,b,c = c,a,b
print(a,b,c)
# type() 函数可以查看变量的类型 只是查看变量类型
print("helloworld") 
print(type("helloworld")) #str string 字符串
print(type(100))   #int 整数
print(type(20.5))  #float  浮点数
print(type(True))  #bool  boolean 布尔值
print(type(None))  #NoneType None 空值
# isinstance() 函数可以判断变量是否是指定类型的实例 如果正确显示 True 否则显示 False
num = 10
print(isinstance(num, int))  # True 
print(isinstance(num, float))  # False