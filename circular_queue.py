class CircularQueue:

    def __init__(self,capacity):
        self.capacity = capacity
        self.front = 0
        self.rear = -1
        self.curr_size = 0
        self.cq = [-1]*capacity

    def push(self,val):

        if self.curr_size == self.capacity:
            print("Circular Queue is Full")
            return

        self.rear = ( self.rear + 1 ) % self.capacity
        self.cq[self.rear] = val
        self.curr_size += 1

    
    def pop(self):

        if self.curr_size == 0:
            print("Circular queue is empty")
            return
        
        self.cq[self.front] = -1
        self.front = (self.front + 1) % self.capacity
        self.curr_size -= 1


    def front_element(self):

        return self.cq[self.front]
    

    def print_circular_queue(self):

        for i in range(0,self.capacity):
            print(self.cq[i],end=" ")

        print()


cq = CircularQueue(3)
cq.push(1)
cq.push(2)
cq.push(3)

print("Current Circular Queue:")
cq.print_circular_queue()

cq.pop()
cq.push(4)

print("Current Circular Queue:")
cq.print_circular_queue()

print("Front Element : ",cq.front_element())

