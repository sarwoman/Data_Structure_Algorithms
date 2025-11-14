Arr = ["a","a","b","b","c","c","c"]

# consecutive character count and compression

n = len(Arr)
index = 0
i = 0
while(i < n):

    ch = Arr[i]
    count = 0

    while(i < n and Arr[i] == ch):
        count += 1
        i = i+1

    if count == 1:
        Arr[index] = ch
        index += 1

    else:
        Arr[index] = ch
        index += 1

        count_str = str(count)

        for j in range(0,len(count_str)):
            Arr[index] = count_str[j]
            index += 1

    
Arr = Arr[0:index]
print(Arr)
print(index)
