class Node:

    def __init__(self,data):
        self.data = data
        self.next = None


def push_front(head1, val):

    global head

    new_node = Node(val)

    if head1 == None:
        head = new_node

    else:
        new_node.next = head1

        head = new_node
    
def push_back(head,val):

    new_node = Node(val)

    if head is None:
        head = new_node
        return
    
    last = head

    while last.next:
        last = last.next

    last.next = new_node

def insert_after(head,key,val):

    curr = head

    while curr is not None:
        if curr.data == key:
            break
        curr = curr.next

    if curr == None:
        print("node not found")

    new_node = Node(val)

    new_node.next = curr.next

    curr.next = new_node

def delete_front(head1):

    global head
    head = head1

    if head1 == None:
        return
    
    temp = head
    head = temp.next
    temp.next = None
    del temp

def delete_last(head):

    temp = head

    if head == None:
        return
    
    while(temp.next.next != None):
        temp = temp.next

    del temp.next

    temp.next = None

def search(head,key):

    if head == None:
        return -1
    
    curr = head
    flag = 0

    while(curr != None):
        if curr.data == key:
            print(f"{key} is present in LL")
            flag = 1
            return
        curr = curr.next

    if flag == 1:
        print(f"{key} is not present")


def delete_middle_element(head,key):

    if head == None:
        return
    
    curr = head
    prev = None

    while(curr != None):

        prev = curr
        curr = curr.next

        if curr.data == key:
            break
    
    prev.next = curr.next
    del curr

    
def print_node(head):

    curr = head

    while curr is not None:

        print(curr.data,end="->")

        curr = curr.next

    print()

head = None
#head = Node(10)
#head.next = Node(20)
#head.next.next = Node(30)
#head.next.next.next = Node(40)

push_front(head,1)
push_front(head,2)
push_front(head,10)

push_back(head,3)

insert_after(head,1,5)

print_node(head)

delete_front(head)

print_node(head)

delete_last(head)

print_node(head)

search(head,5)

delete_middle_element(head,1)

print_node(head)

