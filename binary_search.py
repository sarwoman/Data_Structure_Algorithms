arr = [-1,0,3,4,5,9,12]
target = 5

def recursiveBinarySearch(arr,target,start,end):

    if start <= end:

        mid = start + (end-start)//2

        if arr[mid] > target:
            return recursiveBinarySearch(arr,target,start,mid-1)
        
        elif arr[mid] < target:
            return recursiveBinarySearch(arr,target,mid+1,end)
        
        else:
            return mid
        
    return -1
    

def iterativeBinarySearch(arr,target):

    start = 0
    end = len(arr)-1

    while(start <= end):

        mid = start + (end - start)//2

        if arr[mid] == target:
            return mid
        
        elif arr[mid] > target:
            end = mid-1

        elif arr[mid] < target:
            start = mid + 1

    return -1

result = iterativeBinarySearch(arr,target)

print(f"Target is present at {result}")

start = 0
end = len(arr)-1

result1 = recursiveBinarySearch(arr,target,start,end)

print(f"Target is present at {result1}")