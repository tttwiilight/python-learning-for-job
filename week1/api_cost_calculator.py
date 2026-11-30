#模型单价（元/百万Token） 查询日期为11.30  
models={"qwen_max":{"price_in":2.4,"price_out":9.6},
        "qwen_plus":{"price_in":0.8,"price_out":2},
        "qwen_long":{"price_in":0.5,"price_out":2},
        "qwen_omni":{"price_in":0.8,"price_out":0.1},
        "qwen_turbo":{"price_in":0.6,"price_out":1},
        "qwen_deep_search":{"price_in":54,"price_out":163},
        "qwen_tongyi_flash":{"price_in":0.2,"price_out":0.4}}

#三档场景（假设）
scenarios={"低":{"calls":10_000,"in_token":500,"out_token":200},
           "中":{"calls":100_000,"in_token":500,"out_token":200},
           "高":{"calls":1_000_000,"in_token":500,"out_token":200}}




print(f"{'模型':<20}{'场景':<6}{'月费用(元)':>12}{'单次费用(元)':>14}")

#遍历模型，算出每个模型花费
for model,price in models.items():
    for s,t in scenarios.items():
        cost=t["calls"]*(price["price_in"]*t["in_token"]+price["price_out"]*t["out_token"])/1_000_000
        per_cost=cost/t["calls"]
        print(f"{model:<20}{s:<6}{cost:>12,.2f}{per_cost:>14.6f}")
       
#可自己输入参数版

calls=int(input("请输入每月调用的次数："))
in_token=int(input("平均每次输入的Token："))
out_token=int(input("平均每次输出的Token："))

#月花费函数
def monthly_cost(calls,in_token,out_token,price_in,price_out):
    return calls*(in_token*price_in+out_token*price_out)/1_000_000

print(f"{'模型':<20}{'月费用(元)':>12}{'单次费用(元)':>14}")

for model,price in models.items():
    cost = monthly_cost(calls, in_token, out_token, price["price_in"], price["price_out"])
    per_cost=cost/calls
    print(f"{model:<20}{cost:>14,.2f}{per_cost:>16.6f}")
