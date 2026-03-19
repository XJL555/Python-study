# 作者：XJL
# 2026年03月19日12时12分33
class Person:# 定义一个Person类
    def __init__(self, name, age, height):# 定义构造函数
        self.name = name
        self.age = age
        self.height = height

    def run(self):# 定义一个run方法
        print(self.name + '正在奔跑')

    def eat(self):# 定义一个eat方法
        print(self.name + '正在吃东西')


elephant = Person('大象', 18, 1.75)
print(elephant.name, elephant.age, elephant.height)
elephant.run()
tiger = Person('老虎', 17, 1.65)
print(tiger.name, tiger.age, tiger.height)
tiger.run()

print('-'*50)
print(dir(Person))
print('-'*50)
print(dir(elephant))
print('-'*50)
elephant.name = '大黄蜂'# 修改elephant的name属性
print(elephant.name, elephant.age, elephant.height)