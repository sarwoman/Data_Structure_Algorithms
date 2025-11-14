Arr = [1,2,3,5,4]

n = len(Arr)

pivot = -1

# 1st Step: Find the pivot element

for i in range(n-2,-1,-1):

    if Arr[i] < Arr[i+1]:
        pivot = i
        break

if pivot == -1:
    Arr = Arr[::-1]


# 2nd Step: Find the next larger element and swap it with pivot

for i in range(n-1,pivot,-1):
    if Arr[i] > Arr[pivot]:
        Arr[i],Arr[pivot] = Arr[pivot],Arr[i]
        break

# 3rd Step: Reverse element from pivot+1 to n-1

i = pivot+1
j = n-1

while(i <= j):
    Arr[i],Arr[j] = Arr[j],Arr[i]
    i += 1
    j -= 1

print(Arr)

