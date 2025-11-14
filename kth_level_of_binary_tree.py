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

def kth_level(root,k):

    if root == None:
        return

    if k == 1:
        print(root.data,end=" ")

    kth_level(root.left,k-1)
    kth_level(root.right,k-1)


kth_level(root,2)