# 当使用" from 模块名 import * "调用此模块时，只能调用__all__中限定的功能
__all__ = ["AAA" , "m1"]

AAA = 111
BBB = 222

def m1():
    print("AAAAA")

def m2():
    print("BBBBB")

def m3():
    print(AAA)

def m4():
    print(BBB)