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


def height_of_binary_tree(root):

    if root == None:
        return 0
    
    lheight = height_of_binary_tree(root.left)
    rheight = height_of_binary_tree(root.right)

    return max(lheight , rheight) + 1

def count_of_nodes(root):

    if root == None:
        return 
    
    global count

    count += 1
    count_of_nodes(root.left)
    count_of_nodes(root.right)

    return count


def count_nodes(root):

    if root == None:
        return 0
    
    lcount = count_nodes(root.left)
    rcount = count_nodes(root.right)

    return lcount + rcount + 1

def sum_of_nodes(root):

    if root == None:
        return 0
    
    l_sum_node = sum_of_nodes(root.left)
    r_sum_node = sum_of_nodes(root.right)

    return l_sum_node + r_sum_node + root.data


count = 0
print("count of nodes : ",end = "")
res = count_of_nodes(root)
print(res)

# Another way to calculate number of nodes
print("count of nodes : ",end = "")
res = count_nodes(root)
print(res)

print("Height of binary tree : ",end = "")
res = height_of_binary_tree(root)
print(res)

# Sum of nodes
print("Sum of nodes of binary tree : ",end = "")
res = sum_of_nodes(root)
print(res)

