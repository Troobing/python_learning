# 函数定义与调用
"""
deg 函数名(形式参数):             
    函数体

    return 返回值

函数名(实际参数)           #调用函数
"""

def line():
    print("-----")

line()
line()


# 计算圆的面积
def area_len(l):
    """
    该函数根据圆的半径,计算圆的面积和圆的周长
    l:圆的半径
    area:圆的面积
    len:圆的周长
    """
    area, len = 3.14 * l * l , 2 * 3.14 * l
    return round(area,2) , round(len, 2)

area1, len1 = area_len(float(input("l:")))      #return值以元组形式返回
print(area1, len1)

#函数说明文档：三引号注释，放函数开头 
help(area_len)





# 函数嵌套调用
def f_a():
    print("a")
    f_b()
    print("a")
def f_b():
    print("b")
    f_c()
    print("b")
def f_c():
    print("c")
f_a()





# eg1:
def string(str0):
    """
    统计字符串中元音字母的个数
    str0:输入的字符串
    num:统计的个数
    """
    num = 0
    for i in str0:
        if i in "aeiouAEIOU":
            num += 1
    return num
print(string("aaabbbCCCIII"))


# eg2:
def list(list0):
    """
    计算传入学生成绩的最高分最低分和平均分
    """
    high = max(list0)
    low = min(list0)
    avg = round(sum(list0) / len(list0))
    return high, low, avg
list1 = [35235,5353,13,56,34]
max, min, avg1 = list(list1)
print(f"最高{max}  最低{min}   平均{avg1}")

