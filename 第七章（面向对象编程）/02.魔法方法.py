# 魔法方法是指python中提供的以双下划线开和结尾的特殊方法,用于定义类的特殊行为
# 魔法方法不需要手动调用
# __init__  :初始化方法
# __str__   :字符串表示方法
# __eq__    :比较两个对象是否相等
# __lt__, __le__, __gt__, __gt__    :比较两个对象的大小(小于,小于等于,大于,大于等于)


class  Car:
    def __init__(self, a_brand, a_name, a_price):
        self.brand = a_brand
        self.name = a_name
        self.price = a_price
    def __str__(self):
        return f"{self.name} {self.brand} {self.price}"
    def __eq__(self, other):
        return self.brand == other.brand and self.name == other.name and self.price == other.price
    def __lt__(self, other):
        return self.price < other.price
car1 = Car("BWM", "X5", 500000)
car2 = Car("BWM", "X5", 500000)

print(car1)             #自动调用__str__
print(car1 == car2)     #自动调用__eq__
print(car1 < car2)