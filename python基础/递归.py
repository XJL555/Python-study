# 作者：XJL
# 2026年03月19日12时10分42
import sys

sys.setrecursionlimit(100000)
def sum_numbers(num):
    print(num)

    # 递归的出口（结束条件）很重要，否则会出现死循环
    if num == 1:
        return

    sum_numbers(num - 1)


def f(n):
    # 结束条件
    if n == 1:
        return 1
    return n + f(n - 1)


def step(n):
    if n == 1 or n == 2:
        return n
    return step(n - 1) + step(n - 2)


if __name__ == '__main__':
    # sum_numbers(3)
    print(f(10000))
    # for i in range(1,10):
    #     print(step(i))