arr = [3,4,5,6,7,0,1,2]
target = 7

def search_in_rotated_sorted_array(arr,target):

    start = 0
    end = len(arr)-1

    while(start <= end):

        mid = start + (end-start)//2

        if arr[mid] == target:
            return mid
        
        # In rotated sorted array either left or right at least one should be sorted.

        if arr[start] <= arr[mid]:   # If Left of mid is sorted

            if arr[start] <= target <= arr[mid]:
                end = mid-1

            else:
                start = mid + 1

        else:  # If Right of mid is sorted

            if arr[mid] <= target <= arr[end]:
                start = mid + 1
            else:
                end = mid - 1

    return -1

result = search_in_rotated_sorted_array(arr,target)

print(f"target is found at {result}")