class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self,data):

        while len(self.stack1) > 0:
            self.stack2.append(self.stack1[-1])
            self.stack1.pop()

        self.stack1.append(data)

        while len(self.stack2) > 0:
            self.stack1.append(self.stack1[-1])
            self.stack2.pop()


    def pop(self):
        
        ans = self.stack1[-1]
        self.stack1.pop()
        return ans
    
    def top(self):

        return self.stack1[-1]
    
    def isEmpty(self):

        return len(self.stack1) == 0


qe = MyQueue()

qe.push(1)
qe.push(2)
qe.push(3)

qe.pop()
qe.pop()

print("Top Element is : ",str(qe.top()))