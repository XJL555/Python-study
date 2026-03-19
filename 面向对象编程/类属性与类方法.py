# 作者：XJL
# 2026年03月19日12时49分55
class Tool:
    count = 0  # 类属性，类似于类的全局变量

    def __init__(self, name):
        self.name = name
        Tool.count += 1

    def func(self):
        print(f'{self.name}可以做很多事情')

    @classmethod# 类方法，不需要实例化就可以调用
    def show_tool_count(cls):
        """
        当你不使用对象属性，只使用类属性，类方法
        :return:
        """
        print(cls.count)

    @staticmethod# 静态方法，不需要实例化也不需要类属性
    def help():
        """
        不使用对象属性，也不使用类属性
        :return:
        """
        print('这是一个工具类，作用是实例化各种工具对象')

if __name__ == '__main__':
    tool1 = Tool('斧子')
    print(Tool.count)
    tool2 = Tool('锤子')
    print(Tool.count)
    del tool1
    print(Tool.count)
    # Tool.name='工具类',不要在类外，给类增加类属性
    # print(Tool.name)
    print('-'*50)
    Tool.show_tool_count()
    Tool.help()