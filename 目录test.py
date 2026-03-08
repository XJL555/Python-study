# 作者：XJL
# 2026年03月08日15时00分23
import os
def test(current_path,width):
    """
    目录深度遍历
    :param current_path:
    :param width:
    :return:
    """
    file_list = os.listdir(current_path)
    for file in file_list:
        print(' '* width,file)
        new_path = current_path +'/'+ file
        if os.path.isdir(new_path):
            test(new_path,width+4)
if __name__ == '__main__':
    current_path = 'E:/BaiduNetdiskDownload'
    test(current_path,4)