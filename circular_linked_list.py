class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

def print_node(head):

    curr = head

    while(curr.next != head):
        print(curr.data,end="->")
        curr = curr.next

    print(curr.data,end="->")
    print(curr.next.data,end="->")

def insert_at_front(head,tail,val):

    new_node = Node(val)
    if head == None:
        head = new_node
        tail = new_node
        tail.next = head

    else:
        new_node.next = head
        tail.next = new_node
        head = new_node

    return head,tail

def insert_at_back(head,tail,val):

    new_node = Node(val)

    if head == None:
        head = new_node
        tail = new_node
        tail.next = head

    else:
        tail.next = new_node
        new_node.next = head
        tail = new_node

    return head,tail

def delete_at_front(head,tail):

    if head == None:
        return None, None
    
    if head == tail:
        del head
        return
    
    else:
        temp = head
        head = head.next
        tail.next = head

        temp.next = None
        del temp

    return head,tail


def delete_from_back(head,tail):

    if head == None:
        return None, None
    
    if head == tail:
        del head
        return
    
    else:
        temp = tail

        prev = head

        while(prev.next != tail):
            prev = prev.next

        tail = prev
        prev.next = head
        temp.next = None
        del temp

    return head,tail


head = None
tail = None

head,tail= insert_at_front(head,tail,10)
head,tail = insert_at_front(head,tail,20)

head,tail = insert_at_back(head,tail,30)
head,tail = insert_at_back(head,tail,40)

print_node(head)
print()

head,tail = delete_at_front(head,tail)

print_node(head)
print()

head,tail = delete_from_back(head,tail)

print_node(head)
print()
