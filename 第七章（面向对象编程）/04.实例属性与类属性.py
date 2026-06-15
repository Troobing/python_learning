# 实例属性:实例属性属于每个具体对象的属性,每个对象都是独立的
# 类属性,类属性属于类本身的属性,所有实例共享
# 查找顺序:实例属性>类属性



class  Car:
    wheel = 4           #类属性
    def __init__(self, a_brand, a_name, a_price):
        self.brand = a_brand        #实例属性
        self.name = a_name
        self.price = a_price
        self.wheel = 2
    def __str__(self):
        return f"{self.name} {self.brand} {self.price}"

car1 = Car("BWM", "X5", 500000)

# 先查找实例属性,输出2
print(car1.wheel)     
# 通过类名查找类属性
print(Car.wheel)       