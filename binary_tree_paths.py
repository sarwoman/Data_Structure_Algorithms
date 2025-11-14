class Node:

    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)


def binary_tree_paths(root,path,res):

    if root.left == None and root.right == None:
        res.append(path)
        return
    
    if root.left:
        binary_tree_paths(root.left , path + "->" + str(root.left.data) , res)

    if root.right:
        binary_tree_paths(root.right , path + "->" + str(root.right.data) , res)


res = []
path = str(root.data)

binary_tree_paths(root,path,res)

print(res)