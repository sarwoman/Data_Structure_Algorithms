class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

head1 = Node(1)
head1.next = Node(3)
head1.next.next = Node(5)

head2 = Node(2)
head2.next = Node(3)
head2.next.next = Node(6)

def merge_two_sorted_linked_list(head1,head2):


    if head1 == None or head2 == None:
        if head1 == None:
            return head2
        elif head2 == None:
            return head1
    
    if head1.data <= head2.data:
        head1.next = merge_two_sorted_linked_list(head1.next,head2)
        return head1
    
    else:
        head2.next = merge_two_sorted_linked_list(head1,head2.next)
        return head2
    
def print_node(head):
    curr = head

    while(curr != None):
        print(curr.data,end="->")
        curr = curr.next

    print()

head = merge_two_sorted_linked_list(head1,head2)

print_node(head)



