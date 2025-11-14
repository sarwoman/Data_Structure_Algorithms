arr = [6,8,0,1,3]

res = [0]*len(arr)

stack = []

for j in range(len(arr)-1,-1,-1):

    while(len(stack) > 0 and stack[-1] <= arr[j]):
        stack.pop()

    index = j

    if len(stack) == 0:
        res[index] = -1

    else:
        res[index] = stack[-1]
    
    stack.append(arr[j])

print(res)
