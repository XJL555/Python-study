# 作者：XJL
# 2026年03月19日10时58分50
def demo1():
    global num
    print(num)
    num = 2
    print(f'demo1函数里边 修改后{num}')

if __name__ == '__main__':
    num = 10
    print(f'函数调用前{id(num)}')
    demo1()
    print(f'函数调用后{num}，地址{id(num)}')