# match...case适用于某个变量的多个固定值进行分支判断
# 条件判断涉及复杂逻辑判断，范围比较和组合条件用if语句

# eg1
day = input("今天星期几？：")

match day:
    case "1":
        print("周一")
    case "2":
        print("周二")
    case "3":
        print("周三")
    case "4":
        print("周四")
    case "5":
        print("周五")
    case "6" | "7":     #或(or)
        print("周天")
    case _:     # _ 等价else
        print("重新输入")



# eg2
num1 = float(input("num1=:"))
num2 = float(input("num2=:"))
oper = input("输入运算符：")

match oper:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/" if num2 != 0:      #加一层判断
        print(num1 / num2)
    case _:
        pass    #占位符，略过
        print(False)


