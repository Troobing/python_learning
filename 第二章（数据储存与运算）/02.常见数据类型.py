# int       整数
# float     浮点数
# str       字符串
# bool      布尔
# NoneType  空值

# type()来得到数据的类型 
print(type("Hello"))

# isinstance()检查数据是否属于指定的类型
print(isinstance(111,bool))



# 字符串
# 定义字符串的三种方式
s1 = 'Hello'
s2 = "Python"
s3 = """
    I am a good boy
"""
print(s3)
print(type(s1), type(s2), type(s3))

# 字符串拼接，+（只能拼接字符串和字符串）
slogan1 = "good" "boy"
print(slogan1)

slogan2 = "good" + "boy"
print(slogan2)

msg1 = "aaa"
msg2 = "bbb"
print(msg1 + "," + msg2 + "," + "ccc ")

age = 18
print("我的年龄是" + str(age))

# 字符串格式化  
# 方式一：%s(占位符)
s1 = 1
s11 = 11
print("2 + 2 = %s + %s" % (s1,s11))
# 方式二：f"内容{变量/表达式}"  --一般用这个
s2 = 2
print(f"2 + 2 = {s2}")

name = "kk"
fruit = "apple"
print(f"Hello, my name is {name}, i like {fruit}")