# 捕获异常
"""
try:
    可能出现异常的代码1
    可能出现异常的代码2
    ....

except 异常类型 as 变量名:
    出现异常时的预案

finally:
    不管出不出现异常,都会执行的代码

"""

try:
    pass
    # print(name)             
except NameError as e:
    print("出错了，错误信息：",e)
except IndexError:
    print("...")

# 异常捕获一个个匹配
