#电商订单计算器：
#定义一个函数，用于根据传入的一批商品信息（商品名、价格、数量）、
#优惠（优惠券、积分折扣）、运费信息来计算订单总金额。
#优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
#积分折扣需要商品总金额满5000才可以使用，100积分抵扣1元（且抵扣金额
#不能超过商品总价，积分只能整百抵扣。）

def total_cost(*args,coupon=0,score=0,express=0):
    
    product=[i[1]*i[2] for i in args]
    price=sum(product)
    
    if price>=5000 and coupon<=price:
        price-=coupon
        
    if price>=5000 and score//100<=price:
        price-=score//100
    
    price+=express
        
    return price


p=total_cost(("鼠标",100,2),("电脑",1000,3),coupon=30,score=900,express=9.9)
print(p)
