arr = [1,1,2,2,3,3,4,5,5]

def single_element_in_sorted_array(arr):

    start = 0
    end = len(arr) - 1
    n = len(arr)

    if n == 1:
        return arr[0]
    
    while(start <= end):

        mid = start + (end-start)//2

        if mid == 0 and arr[0] != arr[1]:
            return mid
        
        if mid == n-1 and arr[n-1] != arr[n-2]:
            return mid
        
        if arr[mid-1] != arr[mid] and arr[mid] != arr[mid+1]:
            return mid
        
        if mid % 2 == 0 : # even number of elements on both sides

            if arr[mid-1] == arr[mid]:
                end = mid - 1
            else:
                start = mid + 1

        else:  # odd number of element on both side

            if arr[mid-1] == arr[mid]:
                start = mid + 1
            else:
                end = mid - 1

    return -1

result = single_element_in_sorted_array(arr)

print(f"Single element is found at {result}")
