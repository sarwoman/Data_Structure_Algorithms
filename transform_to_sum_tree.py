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


def transform_to_sum_tree(root):

    if root == None:
        return 0
    
    leftSum = transform_to_sum_tree(root.left)
    rightSum = transform_to_sum_tree(root.right)

    root.data += leftSum + rightSum

    return root.data

def preOrder(root):

    if root == None:
        return
    
    print(root.data,end=" ")
    preOrder(root.left)
    preOrder(root.right)

print("Befor Conversion:")
preOrder(root)
print()
transform_to_sum_tree(root)

print("After Conversion:")
preOrder(root)
print()

