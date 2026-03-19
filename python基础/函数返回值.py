# 作者：XJL
# 2026年03月19日12时06分16
def measure():
    """
    掌握返回多个值时，如何去处理
    :return:
    """

    print("开始测量...")
    temp = 39
    wetness = 10
    print("测量结束...")

    return temp, wetness


ret1 = measure()
print(ret1)