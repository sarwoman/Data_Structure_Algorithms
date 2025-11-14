Arr = [1,2,8,4,5]

# Iterative Way

def isSorted(Arr):

    i = 1
    is_array_sorted = True

    while(i < len(Arr)):
        if Arr[i] < Arr[i-1]:
            is_array_sorted = False
            break

        i += 1

    return is_array_sorted

print(isSorted(Arr))


# Recursive Approach

def recursive_is_sorted(Arr,n):

    if n == 0 or n == 1:
        return True
    
    return Arr[n-1] >= Arr[n-2] and recursive_is_sorted(Arr,n-1)

print(recursive_is_sorted(Arr,len(Arr)))