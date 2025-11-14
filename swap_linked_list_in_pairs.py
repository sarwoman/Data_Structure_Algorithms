class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

def swap_nodes_in_pairs(head):

    if head == None or head.next == None:
        return head
    
    first = head
    second = head.next
    prev = None

    while first !=None and second != None:

        third = second.next
        second.next = first
        first.next = third

        if prev != None:
            prev.next = second
        else:
            head = second

        prev = first
        first = third

        if third != None:
            second = third.next

        else:
            second = None

    return head

def print_node(head):

    curr = head

    while(curr != None):
        print(curr.data,end="->")
        curr = curr.next

    print()


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print_node(head)

head = swap_nodes_in_pairs(head)

print_node(head)

