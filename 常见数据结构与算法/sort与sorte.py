# 作者：XJL
# 2026年03月21日17时16分40
my_list = "This is a test string from Andrew".split()
print(my_list)

my_list.sort(key=str.lower)#按小写字母排序
print(my_list)

print('-' * 50)
student_tuples = [
    ('jane', 'B', 12),
    ('john', 'A', 15),
    ('dave', 'B', 10),
]

print(sorted(student_tuples, key=lambda x: x[2]))#按第三个元素排序

print('-' * 50)

class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age

        def __repr__(self):#__str__方法返回字符串类型，__repr__方法返回非字符串类型
            """
            相对于__str__来说，更方便，可以返回非字符串类型
            :return:
            """
            return repr((self.name, self.grade, self.age))

student = Student('john', 'A', 15)
student_objects = [
    Student('john', 'A', 15),
    Student('jane', 'B', 12),
    Student('dave', 'B', 10),
]

print('-'*50)
print(sorted(student_objects,key=lambda student:student.age))#按年龄排序

from operator import itemgetter, attrgetter
print('使用operator系列')
print(sorted(student_tuples, key=itemgetter(0)))#按第一个元素排序
print(sorted(student_objects,key=attrgetter('age')))#按年龄排序

print('使用operator系列,多列排序')
print(sorted(student_tuples, key=itemgetter(1,2)))
print(sorted(student_tuples, key=lambda x: (x[1],-x[2]))) #第一列升序，第二列降序
print(sorted(student_objects, key=attrgetter('grade', 'age'),reverse=True))#按年龄降序，年级升序

print('查看排序稳定性')
data = [('red', 1), ('blue', 1), ('red', 2), ('blue', 2)]
print(sorted(data, key=itemgetter(0)))#按第一个元素排序，red和blue的顺序不变

mydict = { 'Li'   : ['M',7],
           'Zhang': ['E',2],
           'Wang' : ['P',3],
           'Du'   : ['C',2],
           'Ma'   : ['C',9],
           'Zhe'  : ['H',7] }

print(sorted(mydict.items(),key=lambda x:x[1][1]))


gameresult = [
    { "name":"Bob", "wins":10, "losses":3, "rating":75.00 },
    { "name":"David", "wins":3, "losses":5, "rating":57.00 },
    { "name":"Carol", "wins":4, "losses":5, "rating":57.00 },
    { "name":"Patty", "wins":9, "losses":3, "rating": 71.48 }]
print('-'*50)
print(sorted(gameresult,key=lambda x:x['rating']))

print(sorted(gameresult , key=itemgetter("rating","name")))