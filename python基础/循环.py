# 作者：XJL
# 2026年03月18日20时02分48
def use_while1():
    i = 1

    # 2. 使用 while 判断条件
    while i <= 5:
        # 要重复执行的代码
        print("Hello Python")

        # 处理计数器 i
        i = i + 1

    print(f'循环结束，i的值{i}')

def use_continue():
    # 0. 定义最终结果的变量
    result = 0

    # 1. 定义一个整数的变量记录循环的次数
    i = 0

    # 2. 开始循环
    while i <= 100:

        if i % 2 == 1:
            i += 1
            continue #跳出本轮循环
        result += i

        # 处理计数器
        i += 1

    print(f"0~100之间的数字求和结果 = {result} i={i}")

def use_break():
    # 0. 定义最终结果的变量
    result = 0

    # 1. 定义一个整数的变量记录循环的次数
    i = 0

    # 2. 开始循环
    while i <= 100:

        if result > 2000:
            break #跳出本次循环
        result += i

        # 处理计数器
        i += 1

    print(f"0~100之间的数字求和结果 = {result} i={i}")

def use_print():
    print("Hello", end='')  # 不要换行
    print('world', end=' ')  # 带有一个空格
    print('howareyou')

def use_for():
    for i in range(10): # i依次从0取到9
        if i == 15:
            print('i is 15')
            break
        else:
            print('i')

if __name__ == '__main__':
    # use_while1()
    # use_continue()
    # use_break()
    # use_print()
    use_for()