# 作者：XJL
# 2026年03月19日12时39分30
class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print("吃---")

    def drink(self):
        print("喝---")

    def run(self):
        print("跑---")

    def sleep(self):
        print("睡---")

class Dog(Animal):# 单继承
    def __init__(self, name, color):
        super().__init__(name)  # 子类对象调用父亲的init
        self.color = color

    def bark(self):# 子类新增方法
        print(f'{self.name}汪汪叫{self.color}--')

    def run(self):
        super().run()# 子类重写父类的run方法
        print(f'{self.name}跑的快')

class XiaoTianQuan(Dog):# 多继承
    def __init__(self, name, color, age):# 子类新增属性
        super().__init__(name, color)# 调用父类的init
        self.age = age

    def fly(self):
        print(f'{self.name}飞天--{self.color}--{self.age}')

if __name__ == '__main__':
    wangcai = Dog('旺财', '黄色')
    wangcai.bark()
    wangcai.run()
    xiaotianquan = XiaoTianQuan('哮天犬', '黑色', 20)
    xiaotianquan.fly()