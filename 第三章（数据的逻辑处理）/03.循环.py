# while循环
# eg1：输出十遍
i = 0
while i < 10:
    print("aaa")
    i += 1
else:   #循环结束
    print("over")

# eg2：从一到一百的偶数之和
total = 0
i = 1
while i <= 100:
    if i % 2 == 0:
        total += i
    i += 1
else:
    print(total)





# for循环
# eg1:依序输出
msg = "Hello-Python"
for i in msg:
    print(i, end = "")
else:
    print("\n","over")

#eg2：计算1-100之间所有的奇数和
total1 = 0
for i in range(1,101):
    if i % 2 != 0:
        total1 += i
else:
    print(total1)

# eg3:计算100-500之间所有3的倍数的数字之和
total2 = 0
for i in range(100,501):
    if i % 3 == 0:
        total2 += i
else:
    print(total2)







# 嵌套循环
# eg1：打印五行十列的*
m = 10
n = 5
for i in range(n):
    for j in range(m):
        print("*",end = " ")
    print( )
        
# eg2:打印乘法表
a = 10
for i in range(1,a):
    for j in range(1,i+1):
        print(f"{j} x {i} = {j*i}" , end = "\t")
    print()






# break --跳出当前循环      continue --结束当前循环，进入下一轮循环     (这两个只出现在循环中)
# eg1：登录账户
ok_username = "aa"
ok_password = "bb"
while True:
    username = input("username:")
    password = input("password:")

    if username == "" or password == "":
        print("Again!")
    elif username == ok_username and password == ok_password:
        print("Welcome")
        break
    else:
        print("Again!")

# eg2：猜数字
import random
random_num = random.randint(1,100) #生成随机数  
while True:
    num = int(input("num:"))
    if num > random_num:
        print("大了") 
        continue        #跳过此循环，避免输出“结束”
    elif num < random_num:
        print("小了")
        continue
    else:
        print("OK")
        break
    print("结束")
