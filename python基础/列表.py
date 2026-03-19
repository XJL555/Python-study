# 作者：XJL
# 2026年03月19日11时06分59
#基础使用
name_list = ["zhangsan", "lisi", "wangwu"]
# 1 取值
print(name_list[0])
# 查找元素
print(name_list.index('wangwu'))

# 2 修改
name_list[1] = '李四'
print(name_list)

# 3 添加
name_list.append('王五')
print(name_list)

#插入指定位置
name_list.insert(1, '王小美')
print(name_list)

# extend 方法可以把其他列表中的完整内容，追加到当前列表的末尾
temp_list = ["孙悟空", "猪二哥", "沙师弟"]
name_list.extend(temp_list)
print(name_list)

# 4 删除
# 删除指定位置元素
name_list.pop(2)
print(name_list)

# 删除指定元素
name_list.remove('孙悟空')
print(name_list)

# 5 排序
name_list.sort()#默认升序
print(name_list)
name_list.reverse()#反转
print(name_list)

# 6 统计元素个数
print(name_list.count('wangwu'))

# 7 长度
print(len(name_list))

# 8 遍历
for name in name_list:
    print(name)

print('-'*50)
i = 0
while i < len(name_list):
    print(name_list[i])
    i += 1

# 9