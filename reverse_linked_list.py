class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

def reverse_linked_list(head):

    prev = None
    curr = head
    next = None

    while(curr != None):

        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

    return prev


def print_node(head):
    curr = head

    while(curr != None):
        print(curr.data,end="->")

        curr = curr.next

    print()

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

print_node(head)

head = reverse_linked_list(head)

print_node(head)
