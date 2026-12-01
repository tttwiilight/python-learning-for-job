
# 题目 1
# 定义一个函数，根据传入的分数，计算对应的分数等级并返回。
# 分数 >= 90：A
# 分数 >= 75：B
# 分数 >= 60：C
# 分数 < 60：D

def score(s):
    if s>=90:
        return "A等"
    elif s>=75:
        return "B等"
    elif s>=60:
        return "C等"
    else:
        return "D等"
score_1=float(input("输入数字:"))
print(score(score_1))

# 题目 2
# 定义一个函数，用于判断一个字符串是否是回文串，返回 bool 值。
# 把字符串反转，如果和原字符串相同，就是回文串。（如："level"、"radar"、"黄山落叶松叶落山黄"）

def b(a):
    return a==a[::-1]
        
print(b("level"))


# 题目 3
# 定义一个函数：完成时间转换功能，将传入的秒转换为小时、分钟、秒。
def t(s):
    h=s//3600
    m=(s%3600)//60
    se=s%60
    return h,m,se
h,m,se=t(3666)
print(f"是{h}小时{m}分钟{se}秒")

# 题目 4
# 定义一个函数：根据传入的三角形三个边的边长，判定三角形的类型（等边、等腰、普通，或者不能构成三角形）。
def tri(a,b,c):
    if a+b<=c or b+c<=a or a+c<=b:
        return "不构成三角形"
    elif a==b==c:
      return "是等边三角形"
    elif a==b or a==c or b==c:
        return "是等腰三角形"
    else:
        return "是普通三角形"

print(tri(1, 2, 1))
