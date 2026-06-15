# eg1
num = 10
if num >5:
    print("ture")
    



# eg2：登录账号密码
ok_account = 111
ok_password = 222

account = int(input("account:"))
password = int(input("password:"))

if account == ok_account and password == ok_password:
    print("ok")

# if account != ok_account or password != ok_password:
#     print("no")

else:
    print("no")




#eg3：判断闰年
year = int(input("year:"))

if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
    print("ok")
else:
    print("no")




# if--elif--else
num = int(input("num:"))
if num == 0:
    print(0)
elif num > 0:
    print("正数")
else:
    print("负数")




# eg4：判断三角形
a = int(input("边长："))
b = int(input("边长："))
c = int(input("边长："))

if a + b >c and a + c > b and b + c > a :
    if a == b == c :
        print("等边三角形")
    elif a == b or a == c or b == c :
        print("等腰三角形")
    else:
        print("普通三角形")
else:
    print("不能构成三角形")