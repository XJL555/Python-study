# 作者：XJL
# 2026年03月19日10时55分54
def test1():
    print("*" * 50)
    print("test 1")
    print("*" * 50)

def test2():
    print("-" * 50)
    print("test 2")
    test1()
    print("-" * 50)

if __name__ == "__main__":
    test2()