# List Implementation of Queue

queue = []

queue.append('a')
queue.append('b')
queue.append('c')

print("Initial Queue:")
print(queue)
print("\nElements dequeued from queue")

print(queue.pop(0))
print(queue.pop(0))
print(queue.pop(0))

print("Queue after removing elements")
print(queue)


# Implementation using collections.deque

from collections import deque

q = deque()

q.append('d')
q.append('e')
q.append('f')

print("Initial queue")
print(q)
print("Elements dequeued from the queue")

print(q.popleft())
print(q.popleft())
print(q.popleft())

print("\nqueue after removing elements")
print(q)


# Implementation using queue.Queue

from queue import Queue

q = Queue(maxsize=3)

q.put('I')
q.put('L')
q.put('U')

print("Queue is full : ",q.full())

print("Elements dequeued from the queue")

print(q.get())
print(q.get())
print(q.get())

print("Queue is empty : ",q.empty())


# Linked List Implementation of Queue

class Node:

    def __init__(self,data):
        self.data = data
        self.next = None

class Queue1:

    def __init__(self):
        self.front = None
        self.rear = None

    def isEmpty(self):

        return self.front is None
    
    def enqueue(self,data):

        new_node = Node(data)

        if self.isEmpty():
            self.front = new_node
            self.rear = new_node
            #self.printQueue()
            return
        

        self.rear.next = new_node
        self.rear = new_node
        #self.printQueue()


    def dequeue(self):

        if self.isEmpty():
            print("Queue is empty")
            return
        
        temp = self.front

        self.front = self.front.next

        if self.front is None:
            self.rear = None

        del temp

        #self.printQueue()


    def printQueue(self):

        temp = self.front
        print("Current Queue : ")
        while temp is not None:
            print(temp.data,end=" ")
            temp = temp.next

        print()


q = Queue1()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.printQueue()
        
q.dequeue()
q.dequeue()

q.printQueue()


# Deque ( Doubly ended queue) from collections

from collections import deque

# Add element to end

dq = deque()

dq.append(100)
dq.append(200)
dq.append(300)

print("Current Deque : ",dq)

# Add elements to front

dq.appendleft(400)
dq.appendleft(500)

print("Current Deque : ",dq)

#delete elements from end

dq.pop()
dq.pop()

print("Current Deque : ",dq)

# delete element from front

dq.popleft()
dq.popleft()


print("Current Deque : ",dq)