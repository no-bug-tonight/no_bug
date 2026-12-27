# 递归
# 非波拉契数列
# def factorial(n):
#     if n==1 or n == 2:
#         return 1
#     if n<0:
#         return 0
#     return factorial(n-1)+factorial(n-2)
# result = factorial(5)
# print(result)

# 阶乘
def factorial(n):
    if n==1 or n==0:
        return 1
    return n*factorial(n-1)
result = factorial(3)
print(result)