# Stack Implementaion using Class and Object and fixed list size

class Stack:

    def __init__(self,capacity):
        self.capacity = capacity
        self.top = -1
        self.a = [0]*capacity

    def push(self,x):

        if self.top >= self.capacity - 1:
            print("Stack Overflow")

            return False
        
        self.top += 1
        self.a[self.top] = x
        return True
    
    def pop(self):

        if self.top < 0:
            print("Stack Underflow")
            return 0
        
        popped = self.a[self.top]
        self.top -= 1

        return popped
    
    def peek(self):
        if self.top < 0:
            print("stack is empty")
            return 0
        
        return self.a[self.top]
    
    def is_empty(self):
        return self.top < 0
    

s = Stack(5)
s.push(10)
s.push(20)
s.push(30)

print(s.pop(),"popped from stack")

print("Top element is : ",s.peek())

print("Elements present in stack : ",end=" ")

while not s.is_empty():
    print(s.peek(),end=" ")
    s.pop()

print()

# Using dynamic size array or list Implementation of Stack

s = []

s.append(40)
s.append(50)
s.append(60)

# Print and pop the element

print(f"{s[-1]} popped from stack")
s.pop()

print(f"Top element is : {s[-1]}")

print("All elements in stack : ",end=" ")

while s:
    print(s.pop(),end=" ")

print()


# Linked List implementation of Stack

class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

class Stack1:

    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None
    
    def push(self,data):

        # It's like pushing data at front of Linked list

        new_node = Node(data)

        new_node.next = self.head

        self.head = new_node

    def pop(self):

        if self.is_empty():
            print("Stack Underflow\n")

        else:
            temp = self.head
            self.head = temp.next
            del temp


    def peek(self):

        if not self.is_empty():
            return self.head.data
        
        else:
            print("stack is empty\n")

    def print_nodes(self):

        curr = self.head

        while(curr != None):
            print(curr.data,end="->")
            curr = curr.next
        print()



st = Stack1()

st.push(100)
st.push(200)
st.push(300)
st.push(400)

print("Top element is : ",st.peek())

print("Removing two elements : ")
st.pop()
st.pop()

print("Top Element is : ",st.peek())

print("Elements in Stack : ")

st.print_nodes()
