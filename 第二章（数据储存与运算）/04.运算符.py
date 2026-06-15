# 加法      +
# 减法      -
# 乘法      *
# 除法      /
# 整除      //
# 取余      %
# 幂指数    **

print("10 + 4 = ", 10 + 4)
print("10 - 4 = ", 10 - 4)
print("10 * 4 = ", 10 * 4)
print("10 / 4 = ", 10 / 4)
print("10 // 4 = ", 10 // 4)
print("10 % 4 = ", 10 % 4)
print("10 ** 4 = ", 10 ** 4)

# 优先级：() --> ** --> / // % * --> + -

x = float(input("num1:"))
y = float(input("num2:"))
print("x+y=",x+y,"x-y=",x-y)





# 赋值运算符(赋值，不会返回结果)
# =     +=      -=      *=      /=      //=     **=
num1 = 5
num2 = 1
num3 = 1
num2 = num2 + num1
num3 += num1
print(bool(num2 == num3))





# 比较运算符(返回bool值)
# ==      !=      >       >=      <     <=
print("100不等于99吗",100 != 99)






# 逻辑运算符
# and(与)      or(或)       not(非)
print((10 > 8)and(8 > 6))
print(not(10 > 8))

num = float(input("num:"))
print("num在10到20之间:",num > 10 and num < 20)
print("num不在10到20之间:",num < 10 or num > 20)


# all
all(True,True,True,True,False)      #只要有一个False返回False
all(True,True,True)                 #全是True才返回True