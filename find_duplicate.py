# using Dictionary as a space

nums = [1,2,3,4,3]


n = len(nums)
d1 = {}
for i in range(0,n):
    if nums[i] not in d1:
        d1[nums[i]] = 1
    else:
        print(nums[i])



# Using slow fast linked list pointer approach 0(1) space complexity

slow = nums[0]
fast = nums[0]

while(True):

    slow = nums[slow]
    fast = nums[nums[fast]]

    if(slow != fast):
        continue
    else:
        break

slow = nums[0]

while(slow != fast):
    slow = nums[slow]
    fast = nums[fast]

print(slow)
