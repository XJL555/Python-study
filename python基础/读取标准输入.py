# 作者：XJL
# 2026年03月18日19时48分57
def change_input():
    input_str = input("请输入：")
    print("你输入的内容是：", input_str)
    print(type(input_str))

    #大小写转换
    print(chr(ord(input_str)-32))

change_input()