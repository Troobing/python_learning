# 字面量
# 整数（int）
# 浮点数/小数（float）
# 布尔（bool）
# 字符串（str）
# 空值（NoneType）
# 数据容器：列表/元组/集合/字典

print(100, 4.14)  
print(True, False)
print("string")
print(None)

print(True + 1) #布尔类型也是整数类型



# 变量
# python是动态类型语言，一个变量可以储存不同类型的数据
# 但是建议一个变量只储存一个类型的数据
num = 1114.1
print(num)

num = num + 1
print(num)

num = "OK"
print(num)

num = True
print(num)

# 案例
base = 20.7 #基础播放量
incr = 50   #每月新增播放量
base, incr = 20.7, 50   #一次定义多个变量
print("一个月后的播放量：", base + incr)
print("两个月后的播放量：", base + incr + incr)

# 交换
a = 10
b = 20

c = a
a = b
b = c
print(a, b)