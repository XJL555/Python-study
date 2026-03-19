# 作者：XJL
# 2026年03月19日12时42分27
class A:
    def test(self):
        print('A test')

    def demo(self):
        print('A demo')


class B:
    def test(self):
        print('B test')

    def demo(self):
        print('B demo')


class C(A, B):# 多重继承
    def test(self):
        print('C test')

if __name__ == '__main__':
    c = C()
    c.test()
    print(C.__mro__)# 查看继承顺序