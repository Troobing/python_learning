# 存放任意数量的字符
# 不可修改 有序 可迭代
# 索引跟list一致    切片跟list一致

s = "abcdefg"
print(s[1:6:2])



# 字符串常用函数
# find()查找指定字符第一次出现的索引位置
# count()统计指定字符在字符串中出现的次数
# uper() lower() 转大写 转小写
# split() 按照指定字符将字符串切割成列表
# strip()去除字符串中指定的字符
# replace()将字符串中指定的字符替换为新的字符
# startwith()  / endwith()检查字符串是否以指定的字符开头，返回布尔值




# eg1:邮箱格式验证
# 方式一：
mail = input("Email:")
if mail.count("@") == 1 and mail.count(".") >= 1:
    print("OK")
else:
    print("NO")

# 方式二：in
if mail.count("@") ==1 and "." in mail :
    print("OK")



# eg2:判断回文
s1 = "黄山落叶松叶落山黄"
if s1 == s1[::-1]:
    print("yes")
else:
    print("no")




# 用户输入5个字符串，反转后全转为大写，然后记录在列表中，最后将列表内容遍历出来
result = []
# for i in range(5):
#     s = input("str:")
#     s0 = s[::-1].upper()
#     result.append(s0)
result = [input("str:")[::-1].upper() for i in range(5)]
for j in result:
    print(j)
