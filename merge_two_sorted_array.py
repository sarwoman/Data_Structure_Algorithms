nums1 = [1,2,3,0,0,0]

m = 3

nums2 = [2,5,6]

n = 3

index = m+n-1
i = m-1
j = n-1

while(i >= 0 and j >= 0):

    if nums1[i] >= nums2[j]:
        nums1[index] = nums1[i]
        index -= 1
        i -= 1

    else:
        nums1[index] = nums2[j]
        index -= 1
        j -= 1


while( j>= 0):
    nums1[index] = nums2[j]
    index -= 1
    j -= 1

print(nums1)
     