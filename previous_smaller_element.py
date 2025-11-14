arr = [3,1,0,8,6]

res = []

stack = []

for j in range(0,len(arr)):

    while(len(stack) > 0 and stack[-1] >= arr[j]) :
        stack.pop()

    if len(stack) == 0:
        res.append(-1)

    else:
        res.append(stack[-1])

    stack.append(arr[j])

print(res)

