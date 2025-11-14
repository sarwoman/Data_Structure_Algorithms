queue1 = []
queue2 = []

def push(data):

    # First empty queue1 and push all elements in queue2
    while len(queue1) > 0:
        queue2.append(queue1[0])
        queue1.pop(0)

    # second push the new element in queue1
    queue1.append(data)

    # Third empty queue2 and push all elements in queue1
    while len(queue2) > 0:
        queue1.append(queue2[0])
        queue2.pop(0)


    
def pop():

    ans = queue1[0]
    queue1.pop(0)
    return ans

def top():

    return queue1[0]


push(20)
push(30)
push(40)

print("Current Stack is : ",str(queue1))

print("Top element is : ",top())


# Using Class Implementing stack using two queues

class MyStack:

    def __init__(self):
        self.queue1 = []
        self.queue2 = []

    def push(self,data):

        while len(self.queue1) > 0:
            self.queue2.append(self.queue1[0])
            self.queue1.pop(0)

        self.queue1.append(data)

        while len(self.queue2) > 0:
            self.queue1.append(self.queue2[0])
            self.queue2.pop(0)

    def pop(self):

        ans = self.queue1[0]
        self.queue1.pop(0)
        return ans
    
    def top(self):

        return self.queue1[0]
    
    def isEmpty(self):

        return len(self.queue1) == 0
    

st = MyStack()

st.push(1)
st.push(2)
st.push(3)

st.pop()
st.pop()

print("Top Element is : ",str(st.top()))
