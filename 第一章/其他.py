# 定义常量，一般名字大写
PI = 3.14159





# 转义字符
# \'    单引号
# \"    双引号
# \n    换行符
# \t    制表符（增加缩进，一个tab大小）

print("Hello的意思是\"你好\"")
print("Hello\nnice to meet you")
print("\tnice to meet you")




# 类型转换其他类型转换为int str float bool
# int()    str()   float()   bool()




# 精度损失解决方法
# 一：round(num,ndigits)
print(round(3.14159,3))     #保留小数位3位
# 二：用Decimal解决
from decimal import Decimal
a1 = Decimal("0.1")
b1 = Decimal("0.2")
print(a1 + b1)





# range     --均不包含end（前闭后开）
# range(end) 获取从0开始到end结束的数字序列
# range(start, end) 获取从start开始，到end结束的数字序列
# rang(start, end, step) 获取从start开始，end结束的数字序列，step为步长






# 类型推断：python会自动根据变量的赋值推断出变量的类型 
# 类型注解(并非强制检查)
a: int = 10
b: list[str] = ["a", "b"]
c: dict[str, int] = {"a":1, "b":2}
d: tuple[str, int, bool] = ("a" , 1 , True)
e:list[str | bool] = ["a" , True]
# b.append(1)
# print(b)

# 函数类型注解：    参数类型            返回值类型
def Fiction(a:list[str], *args: tuple[str, int]) -> int |tuple[int, int, str] :
    return 1