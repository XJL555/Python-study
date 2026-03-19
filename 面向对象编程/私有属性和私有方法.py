# 作者：XJL
# 2026年03月19日12时30分48
class Women:
    """
    私有属性和私有方法只能在类内部访问
    """

    def __init__(self, name, age):
        self.name = name
        self.__age = age#私有属性

    def __secret(self):
        print(f'{self.name} 年龄{self.__age}')

    def boy_friend(self):
        self.__secret()#私有方法


if __name__ == '__main__':
    xiaohong = Women('小红', 18)
    xiaohong.boy_friend()