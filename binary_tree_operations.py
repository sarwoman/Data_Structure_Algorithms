class Node:

    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def printPreorder(node):

    if node is None:
        return
    
    print(node.data,end = " ")
    printPreorder(node.left)
    printPreorder(node.right)


def printInorder(node):

    if node is None:
        return
    
    printInorder(node.left)
    print(node.data,end=" ")
    printInorder(node.right)


def printPostorder(node):

    if node is None:
        return
    
    printPostorder(node.left)
    printPostorder(node.right)
    print(node.data,end = " ")

def level_order_traversal(root):

    if root is None:
        return []
    
    # Create an empty queue for level order traversal

    q = []
    res = [] # create an empty list for storing final results

    # Enqueue root
    q.append(root)
    current_level = 0

    while q:

        len_q = len(q)
        res.append([])

        for _ in range(len_q):

            # Add queue element to result and remove it from queue

            node = q.pop(0)
            res[current_level].append(node.data)

            # Enqueue Left Child

            if node.left is not None:
                q.append(node.left)

            # Enqueue Right Child

            if node.right is not None:
                q.append(node.right)

        current_level += 1

    return res


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.right = Node(6)

print("PreOrder Traversal : ")
printPreorder(root)
print()

print("InOrder Traversal : ")
printInorder(root)
print()

print("PostOrder Traversal : ")
printPostorder(root)
print()

res = level_order_traversal(root)

print("Level Order Reversal : ")
print(res)
print()

print("Level Order Line by Line:")

for i in range(0,len(res)):
    for j in range(0,len(res[i])):
        print(res[i][j],end=" ")

    print()



