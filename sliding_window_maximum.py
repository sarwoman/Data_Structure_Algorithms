arr = [1,3,-1,-3,5,3,6,7]

k = 3

# Maximum element of first k window

max_element = max(arr[0:k])
res = []
res.append(max_element)

for j in range(1,len(arr)-k+1):

    if arr[j-1] != res[-1] and arr[j+k-1] <= res[-1]:
        res.append(res[-1])
    else:
        res.append(max(arr[j:j+k]))

print(res)