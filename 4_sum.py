nums = [-2,-1,-1,1,1,2,2]
target = 0

nums.sort()

res = []

for i in range(0,len(nums)):

    if i > 0 and nums[i] == nums[i-1]:
        continue

    for j in range(i+1,len(nums)):
        k = j+1
        l = len(nums)-1

        while(k < l):

            temp = []
            total_sum = nums[i] + nums[j] + nums[k] + nums[l]

            if total_sum > target:
                l -= 1
            elif total_sum < target:
                k += 1
            else:
                temp.append(nums[i])
                temp.append(nums[j])
                temp.append(nums[k])
                temp.append(nums[l])

                temp.sort()

                if temp not in res:
                    res.append(temp)

                k += 1
                l -= 1

                while(k < l and nums[k] == nums[k-1]):
                    k += 1
                    
    while(j < len(nums) and nums[j] == nums[j-1]):
        j += 1

print(res)