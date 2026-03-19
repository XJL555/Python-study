# 作者：XJL
# 2026年03月19日12时47分19
# 多态：同一条指令，不同的对象，产生的行为是不一样的
class Dog(object):

    def __init__(self, name):
        self.name = name

    def game(self):
        print("%s 蹦蹦跳跳的玩耍..." % self.name)


class XiaoTianDog(Dog):# 继承Dog类

    def game(self):
        print("%s 飞到天上去玩耍..." % self.name)


class Person:
    def __init__(self, name):
        self.name = name

    def game_with_dog(self, dog: Dog):# 定义一个方法，参数为Dog类型
        print("%s 和 %s 快乐的玩耍..." % (self.name, dog.name))
        dog.game()  # 多态


if __name__ == '__main__':
    zhangsan = Person('张三')
    wangcai = Dog('旺财')
    zhangsan.game_with_dog(wangcai)
    xiaotianquan=XiaoTianDog('哮天犬')
    zhangsan.game_with_dog(xiaotianquan)