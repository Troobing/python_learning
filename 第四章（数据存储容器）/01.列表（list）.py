# 一次储存多个数据（元素）
# 元素类型可以不同
# 元素有序，可以重复，可以修改
# 列表名称 = [元素1, 元素2, ...]




# 索引: 
s = [1, 2, 3, 4, 5]
print(type(s)) 
print(s[0])     #正向索引
print(s[-1])    #反向索引

s[1] = 8        #索引值超出范围会报错
print(s[1])

del s[2]        #删除list中的元素
for i in s:
    print(i, end = "")
print()




# 切片：取list中一部分元素
# list[开始索引：结束索引：步长]
l = ["a", "b", "c", "d"]
print(l[0:3])       #step不指定默认1
print(l[0:4:2])
print(l[:4])        #start不指定默认0
print(l[0:-1:1])    #索引能混用
print(l[::1])
print(l[-1:-5:-1])  #可以从后往前截取




# list的常见函数
a = []
a.append(11)        #在列表尾部追加元素
a.insert(0, 11)     #在指定索引位置插入元素
a.remove(11)        #删除列表中第一个匹配的值
a.pop(0)            #删除指定索引位置的元素，未指定默认删除最后一个
a.sort()            #对列表元素进行排序，要求列表元素类型一致
a.reverse()         #对列表进行反转






# eg1:用户输入10个数字，储存到一个列表中，并对列表中数字排序，输出其中最小值，最大值，平均值
b = []
from decimal import Decimal
# numbers = [Decimal(input("num:")) for _ in range(10)]       #列表推导式
for _ in range(10):
    num = Decimal(input("num:"))
    b.append(num)
b.sort()
print(min(b), max(b))       # min(list) / max(list)   --取list元素的最小值/最大值
print(sum(b) / len(b))      # sum(list) / len(list)   --计算list元素的和/长度








# eg2: 合并两个列表
num1 = [5, 6, 56, 25, 7, 8, 14]
num2 = [56, 2, 5, 1, 77, 8, 45]

# 方法一：
for i in num2:
    num1.append(i)
num1.sort()

num0 = []
for j in num1:
    if j not in num0:       #in
        num0.append(j)
print(num1)
print(num0)

# 方法二：      + --直接合并
num_new = sorted(num1 + num2)       #sorted --排序
print(num_new)
num_new = sorted(set(num1 + num2))  #set    --去重
print(num_new)

# 方法三：
# 解包：*
num_new = [*num1 , *num2]
print(num_new)








# eg3: 生成从1-20的平方列表
# 方法一：传统方法
num = []
for i in range(1,21):
    num.append(i**2)
print(num)

# 方法二：列表推导式
num1 = [i**2 for i in range(1,21)]
print(num1)
# [要插入的值 for i in 序列 if 条件]    --119行






# eg4：从一个数字列表中提取所有的偶数，计算其平方，组成一个新的列表
num = [40, 14, 55, 66, 63, 92, 56, 25, 67]
num1 = [i**2 for i in num if i % 2 == 0]
print(num1)