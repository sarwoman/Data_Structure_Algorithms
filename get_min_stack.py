class MinStack:

    def __init__(self):
        self.stack = []
        self.min = float('inf')


    def push(self,val):

        if len(self.stack) == 0:
            self.stack.append(val)
            self.min = val

        if val < self.min:
            self.stack.append(2*val - self.min)
            self.min = val

        else:
            self.stack.append(val)

    def pop(self):

        self.stack.pop()

        if self.stack[-1] <= self.min:
            self.min = 2*self.min - self.stack[-1]

        self.stack.pop()


    def top(self):

        if self.stack[-1] < self.min:
            return self.min
        else:
            return self.stack[-1]
        
    
    def getMin(self):

        return self.min
    

st = MinStack()

st.push(10)
st.push(-4)
st.push(-10)
st.push(50)

#st.pop()

print("Top Element : ",st.top())
print("Minimum Element : ",st.getMin())


