# 作者：XJL
# 2026年03月18日21时40分32
class Node:# 节点类
    def __init__(self, elem=-1, lchild=None, rchild=None):# 初始化
        self.elem = elem
        self.lchild = lchild
        self.rchild = rchild

class BinaryTree:# 二叉树类
    def __init__(self):# 初始化
        self.root = None
        self.help_queue = [] # 辅助队列，用于层序遍历

    def level_build_tree(self,node:Node):# 层序构建树
        self.help_queue.append(node)
        if self.root is None:
            self.root = node
        else:
            if self.help_queue[0].lchild is None:# 左子树为空，则将当前节点设为左子树
                self.help_queue[0].lchild = node#放入左孩子
            else:# 左子树不为空，则将当前节点设为右子树
                self.help_queue[0].rchild = node#放入右孩子
                self.help_queue.pop(0)

    def pre_order(self,node:Node):# 先序遍历
        if node:
            print(node.elem, end=' ')
            self.pre_order(node.lchild)
            self.pre_order(node.rchild)

    def mid_order(self,node:Node):# 中序遍历
        if node:
            self.mid_order(node.lchild)
            print(node.elem, end=' ')
            self.mid_order(node.rchild)

    def last_order(self,node:Node):# 后序遍历
        if node:
            self.last_order(node.lchild)
            self.last_order(node.rchild)
            print(node.elem, end=' ')

    def level_order(self,node:Node):# 层序遍历
        help_queue = [node]
        while help_queue:
            node = help_queue.pop(0)
            print(node.elem, end=' ')
            if node.lchild:
                help_queue.append(node.lchild)
            if node.rchild:
                help_queue.append(node.rchild)

if __name__ == '__main__':
    # 创建二叉树
    tree = BinaryTree()
    for i in range(1, 11):
        new_node = Node(i)
        tree.level_build_tree(new_node)
    tree.pre_order(tree.root)# 先序遍历
    print()
    tree.mid_order(tree.root)# 中序遍历
    print()
    tree.last_order(tree.root)# 后序遍历
    print()
    tree.level_order(tree.root)# 层序遍历