class Node:

    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None


    def search_in_binary_search_tree(self,root,key):

        if root == None:
            return False
        
        if root.data == key:
            return True
        
        if root.data > key:
            return self.search_in_binary_search_tree(root.left,key)

        elif root.data < key:
            return self.search_in_binary_search_tree(root.right,key)


    def inorder(self,root):

        if root == None:
            return
        
        self.inorder(root.left)
        print(root.data,end=" ")
        self.inorder(root.right)

def insert(root,val):

    if root == None:
        return Node(val)
    
    if val < root.data:
        root.left = insert(root.left,val)

    else:
        root.right = insert(root.right,val)

    return root

def getInorderSuccessor(root): # leftmost node in right subtree

    while(root != None and root.left != None):
        root = root.left

    return root


def delete_node(root,key):

    if root == None:
        return
    
    if key < root.data:
        root.left = delete_node(root.left,key)

    elif key > root.data:
        root.right = delete_node(root.right,key)

    elif root.data == key:

        # Deleting node with 0 or 1 children
 
        if root.left == None:
            temp = root.right
            del root
            return temp
        
        elif root.right == None:
            temp = root.left
            del root
            return temp
        
        else: # 2 children
            temp = getInorderSuccessor(root.right)
            root.data = temp.data
            root.right = delete_node(root.right,temp.data)

    return root



# Build Binary Search Tree or insert elements as BST

arr = [3,2,1,7,4,5]

root = None

for i in range(0,len(arr)):
    root = insert(root,arr[i])

# Print Inorder which is in sorted order for BST
print("Inorder before deletion:")
root.inorder(root)
print()


# Search in BST

key = 7

if root.search_in_binary_search_tree(root,key):
    print(f"{key} is present in BST")
else:
    print(f"{key} is not present in BST")


# Delete Node

key = 5
delete_node(root,key)

print("Inorder after deletion:")
root.inorder(root)
print()
