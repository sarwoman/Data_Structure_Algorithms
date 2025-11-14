arr = [3,8,99,-1,-6]


# Insertion Sort

def insertionSort(arr):

    n = len(arr)

    for i in range(1,n):

        curr = arr[i]
        prev = i-1

        while(prev >= 0 and arr[prev] > curr):

            arr[prev+1] = arr[prev]
            prev -= 1

        arr[prev+1] = curr


# Selection sort

def selectionSort(arr):

    n = len(arr)

    for i in range(0,n-1):

        smallestIdx = i

        for j in range(i+1,n):

            if arr[j] < arr[smallestIdx]:
                smallestIdx = j

        swap = arr[i]
        arr[i] = arr[smallestIdx]
        arr[smallestIdx] = swap



# Bubble Sort

def bubbleSort(arr):

    n = len(arr)

    for i in range(0,n-1):

        isSwap = False
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                swap = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = swap
                isSwap = True

    if (isSwap == False):
        return
    
bubbleSort(arr)

print(arr)

selectionSort(arr)

print(arr)

insertionSort(arr)

print(arr)
