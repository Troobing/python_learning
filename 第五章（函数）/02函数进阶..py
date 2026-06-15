# 函数外部定义的变量为全局变量
# 函数内部定义的变量为局部变量（只能在函数内部使用）

# global 在函数中使用已定义的全局变量
num1 = 1
num2 = 2
def num():
    num1 = 100      #跟全局num1不同

    global num2
    num2 = 200
    return num1, num2
print(num())
print(num1, num2)
# 尽量避免在函数中使用全局变量
# global主要用在程序状态，配置和计数器等场景中






# 传参方式：位置参数，关键字参数
def number(n1, n2, n3, n4):
    print(n1, n2, n3, n4)
number(1, 2, 3, 4)      #位置参数（按照顺序传参）
number(n2 = 2, n3 = 3, n1 = 1, n4 = 4)      #关键字参数（顺序不做要求）      
number(1,2,n4 = 4, n3 = 3)      #混合传参：位置参数在前，关键字参数在后
# 位置参数：优点简洁，缺点可读性差|难维护   ---用于参数少，顺序自然
# 关键字参数：优点可读性强|易维护扩展，缺点繁琐     ---用于参数多，易混淆



# 默认参数：函数定义时可对参数赋值，默认参数放在无默认值的参数后
# 调用函数时，不给默认参数传值就用默认赋值，如果对默认参数传参则覆盖默认值



# 不定长参数 
# 位置传递（*args）--*args为元组     def Fiction(*args)   
def F(*args):
    print(max(*args), min(*args))
F(1, 2, 3, 4, 5, 6, 7)

# 关键字传递（**kwargs）--**kwargs为字典
def FF(**kwargs):
    print(*kwargs.keys(), *kwargs.values())
FF(n1 = 1, n2 = 22, n3 = 333)


def FFF(*args, **kwargs):
    avg = sum(args) / len(args)
    if kwargs.get("round") is not None :
        avg = round(avg, kwargs.get("round"))
    return avg
print(FFF(1.01, 2.2, 3.33, 4.4, 5.05, round = 2))





# 函数的参数类型
# 普通参数：数字，布尔，列表， 字符串，元组，集合，字典
# 特殊参数：函数
def a(x, y):
    return x + y
def b(x, y ,c):
    return c(x, y)
print(b(4, 5, a))








# 匿名函数
# lambda 参数列表 : 函数体
add = lambda x, y : x + y
print(add(5, 6))
# 匿名函数一般作为高阶函数的参数使用


data_list = ["C++", "Python", "Jack", "PHP", "C", "Java", "Go", "JavaScript", "Rust"]
data_list.sort(key=lambda item :len(item))      
print(data_list)
