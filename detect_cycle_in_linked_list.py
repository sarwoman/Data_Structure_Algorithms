
class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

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
head.next.next.next.next.next = head.next.next

#print_node(head)

slow = head
fast = head
flag = 0

while(fast != None and fast.next != None):
    slow = slow.next
    fast = fast.next.next

    if slow == fast:
        print("Cycle Exist")
        flag = 1
        break

if flag == 0:
    print("NO Cycle")


# Return the node from where cycle begins and remove the cycle

if flag == 1:
    slow = head
    prev = None

    while(slow != fast):
        slow = slow.next
        prev = fast
        fast = fast.next


    print(slow.data)

    prev.next = None   # To remove the cycle

print_node(head)




