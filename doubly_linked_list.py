class Node:

    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

def push_front(head,data):

    new_node = Node(data)

    if head == None:
        head = new_node
    
    else:
        new_node.next = head
        head.prev = new_node
        head = new_node

    return head

def push_back(head,data):

    new_node = Node(data)

    if head == None:
        head = new_node

    temp = head

    while(temp.next != None):
        temp = temp.next

    temp.next = new_node
    new_node.prev = temp

    return head

def pop_front(head):

    if head == None:
        return None
    
    temp = head

    head = temp.next
    temp.next = None
    del temp

    return head

def pop_back(head):

    if head == None:
        return None
    
    temp = head
    previous = temp

    while(temp.next != None):
        previous = temp
        temp = temp.next

    previous.next = None
    temp.prev = None

    del temp

    return head
    
def print_node(head):

    curr = head

    while(curr != None):
        print(curr.data,end="<=>")
        curr = curr.next

    print("NONE")

head = None

head = push_front(head,5)
head = push_front(head,7)

print_node(head)

head = push_back(head,10)
head = push_back(head,20)

print_node(head)

head = pop_front(head)

print_node(head)

head = pop_back(head)

print_node(head)

