arr = [0,3,8,9,10,7,5,2]

def peak_index_in_mountain_array(arr):

    start = 1
    end = len(arr) - 2

    while(start <= end):

        mid = start + (end-start)//2

        if arr[mid-1] <= arr[mid] >= arr[mid+1]:
            return mid
        
        if arr[mid-1] <= arr[mid]:   # Increasing order in mountain
            start = mid + 1

        elif arr[mid-1] >= arr[mid]:  # Decreasing order in mountain
            end = mid - 1

    return -1

result = peak_index_in_mountain_array(arr)

print(f"Peak value is found at {result}")