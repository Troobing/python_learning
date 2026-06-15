# 计算n的阶乘
# 递归调用
def cal1(n):
    if n > 0 :
        return n * cal(n - 1)
    else:
        return 1
print(cal1(int(input("number:"))))






"""
eg2:定义一个用于根据传入的一批商品信息(商品名、价格、数量)、优惠(优惠券、积分抵扣)、运费信息计算订单的总金额的函数具体规则如下:
1.优惠券需要商品金额满5000才可以使用,且优惠券金额不能超过商品总价。
2.积分抵扣需要商品总金额满5000才可以使用,100积分抵扣1元(且抵扣金额不能超过商品总价，积分只能整百抵扣)。
"""
def cal (coupon = 0, score = 0, express = 0, **kwargs):

    """
    函数用来计算商品总价
    coupon   优惠卷
    score    积分
    express  运费
    **kwargs 商品信息
    """ 

    total = 0
    for goods in kwargs.values():  
        total += goods[0] * goods[1]

    if total > 5000:
        if coupon < total :
            total -= coupon     
        if round(score / 100)< total :
            total -= round(score /100)
    
    total += express
    return total

print(cal(3000, 50000, 100, k1 = [500, 10], k2 = [900, 10], k3 = [30, 200]))












