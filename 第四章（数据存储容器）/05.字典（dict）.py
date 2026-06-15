# 使用键值对来储存数据（key:value），每个键对应一个值
# 键不能重复，可修改
# 空字典
dict0 = {}

# 根据key获取value
# value = dict{key}

# key只能为不可变类型（str， int， float， tuple）

dict1 = {"aaa":"AAA", "bbb":"BBB","ccc":"CCC"}
print(dict1["aaa"])
dict1["bbb"] = "BBBB"
print(dict1)

# 添加/修改：dict[key] = value  (如果key不存在就是添加，已经存在就是修改)
# del 删除字典中指定的键值对: del dict[key]
# pop 删除指定的key并返回对应的value：aa = dict.pop(key)
# 根据key获取value：dict[key]  /  dict.get(key)
# 获取所有的key：dict.keys()
# 获取所有的value：dict.value()
# 获取所有的key-value键值对：dict.items()

print(dict1.keys())
print(dict1.values())
print(dict1.items())
print(dict1.pop("bbb"))
dict1["bbb"] = "BBB"
print(dict1)
del dict1["aaa"]
print(dict1)

# 遍历
for i in dict1.keys():
    print(f"{i}:{dict1[i]}")

for i in dict1.items():
    print(f"{i[0]}:{i[1]}")

for i,j in dict1.items():
    print(f"{i}:{j}")







# eg1
# 简单版
car = {}
while True:
    num = int(input("num:"))
    if num == 1:
        car[input("name:")] = [input("sum:"), input("price:")]
    elif num == 2:
        car[input("name:")] = [input("sum:"), input("price:")]
    elif num == 3:
        del car[input("name:")]
    elif num == 4:
        print(car)
    elif num == 5:
        print("Over")
        break

# 完整版
print("欢迎使用购物车管理系统")

menu = """
1.添加购物车
2.修改购物车
3.删除购物车
4.查询购物车
5.退出
"""
print(menu)

car = {}

while True :
    num = int(input("请输入要执行的操作："))
    match num:
        case 1:
            while True:
                name = input("请输出商品名称：")
                if name in car:
                    print("商品已存在，清重新输入：")
                else:
                    price = float(input("请输入商品价格："))
                    num = int(input("请输入商品数量："))
                    car[name] = {"price": price, "num": num}
                    print("商品已经成功添加")
                    break

        case 2:
            while True:
                name = input("请输入商品名称：")
                if name not in car:
                    print("商品不存在，请重新输入：")
                else:
                    price = float(input("请输入商品价格："))
                    num = int(input("请输入商品数量："))
                    car[name] = {"price": price, "num": num}
                    print("商品已经成功修改")
                    break

        case 3:
            while True:
                name = input("请输入商品名称：")
                if name not in car:
                    print("商品不存在，请重新输入：")
                else:
                    del car[name]
                    print("商品已成功删除")
                    break
        case 4:
            for key in car:
                goods = car[key]
                print(f"商品：{key} , 价格：{goods['price']} , 数量： {goods['num']}")
        case 5:
            break






