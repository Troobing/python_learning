# 类名命名规范:每个单词首字母都大写,单词之间没有分隔符
#对象名.__dict__  会将对象中的所有属性以字典形式输出出来


"""
# 定义类
class 类名
   pass
    
# 创建对象
对象名 = 类名()
对象名.属性名1 = 属性值1
对象名.属性名2 = 属性值2
"""

class Car0:
    pass

c0 = Car0()
# 动态为对象添加属性(很少这样做)
c0.color = "red"        #type:ignore
c0.brand = "BWM"        #type:ignore
c0.name = "X5"          #type:ignore
c0.price = 500000       #type:ignore

print(c0)
print(c0.color)         #type:ignore
print(c0.__dict__)









"""
class 类名
    def __init__(self, 参数列表)
    self.属性名 = 参数值
    seld.属性名 = 参数值
    
# 创建对象
对象名 = 类名(参数列表)
"""

class Car1:
    #__init__是初始化的方法，会在对象创建时自动执行，可以在该方法中为对象设置对应的属性
    # self:是第一个参数，表示当前所创建出来的实例对象
    def __init__(self, c_brand, c_name, c_price):
        self.brand = c_brand
        self.name = c_name
        self.price = c_price

c1 = Car1("BWM", "X5", 500000)
print(c1.__dict__)










# 定义类 实例方法
class  Car2:
    def __init__(self, a_brand, a_name, a_price):
        self.brand = a_brand
        self.name = a_name
        self.price = a_price
    def running(self):
        print(f"{self.name} {self.brand} 正在高速行驶中...")
    def total_cost(self, discount, rate):
        cost = self.price * discount + self.price * rate
        return(cost)
    
car2 = Car2("BWM", "X5", 500000)
car2.running()
print(car2.total_cost(0.9, 0.2)) 


