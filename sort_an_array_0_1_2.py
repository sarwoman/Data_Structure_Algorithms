arr = [1,0,2,2,0,1,0,1,0]

d1 = {}

for i in range(0,len(arr)):

    if arr[i] not in d1:
        d1[arr[i]] = 1
    else:
        d1[arr[i]] += 1

print(d1)

index = 0

for j in range(0,d1[0]):
    arr[index] = 0
    index += 1

for j in range(0,d1[1]):
    arr[index] = 1
    index += 1

for j in range(0,d1[2]):
    arr[index] = 2
    index += 1

print(arr)

# Using Dutch National Flag Algorithm

Arr = [1,2,2,1,0,0,0,1,0,2]

low = 0
mid = 0
high = len(Arr)-1

while(mid <= high):

    if Arr[mid] == 0:
        Arr[low],Arr[mid] = Arr[mid],Arr[low]
        low += 1
        mid += 1

    elif Arr[mid] == 1:
        mid += 1

    else:
        Arr[mid],Arr[high] = Arr[high],Arr[mid]
        high -= 1

print(Arr)

