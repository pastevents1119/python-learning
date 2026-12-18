name = input("请输入姓名：")
age = input("请输入年龄：")
city = input("请输入城市：")
# name只是一个变量，存储了用户输入的姓名，input()函数会暂停程序的执行，等待用户输入，并将输入的内容作为字符串返回给变量name。同样地，age和city也存储了用户输入的年龄和城市。
print("-" * 30)
#print()函数用于输出信息到控制台，f-string是一种格式化字符串的方式，可以在字符串中嵌入变量的值。{name}、{age}和{city}分别表示变量name、age和city的值会被替换到对应的位置。
print(f"姓名：{name}")
print(f"年龄：{age}")
print(f"城市：{city}")
print(f"明年我就{int(age) + 1}岁了")
print("-" * 30)