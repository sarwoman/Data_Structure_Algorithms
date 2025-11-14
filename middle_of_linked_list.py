class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

    
#Brute Force Approach

def middle_of_linked_list(head):

    curr = head
    count = 0

    while(curr != None):
        count += 1
        curr = curr.next

    middle = ( count // 2 ) + 1

    new_count = 0
    temp = head
    
    while(temp != None):
        new_count += 1
        if new_count == middle:
            break
        temp = temp.next

    return temp

def print_node(head):
    curr = head

    while(curr != None):
        print(curr.data,end="->")

        curr = curr.next

    print()


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
#head.next.next.next.next.next = Node(6)

#head = middle_of_linked_list(head)

#print_node(head)

# Using slow fast pointer Approach

def middle_element(head):

    slow = head
    fast = head

    while(fast != None and fast.next != None):
        slow = slow.next
        fast = fast.next.next

    return slow

head = middle_element(head)

print_node(head)
