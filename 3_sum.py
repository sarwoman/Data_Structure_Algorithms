nums = [-1,0,1,2,-1,-4]

# Brute force 0(n^3)

res = []
for i in range(0,len(nums)):
    for j in range(i+1,len(nums)):
        for k in range(j+1,len(nums)):
            temp = []
            if nums[i] + nums[j] + nums[k] == 0:
                temp.append(nums[i])
                temp.append(nums[j])
                temp.append(nums[k])
                temp.sort()
                if temp not in res:
                    res.append(temp)

print(res)
            
# Using Hashing/dictionary/map 0(n^2)

res = []
d1 = {}
for i in range(0,len(nums)-2):  # a+b+c = 0
    first = nums[i]

    for j in range(i+1,len(nums)-1):
        temp = []
        second = nums[j]

        third = -first-second

        if third not in d1:
            d1[third] = 1
        else:
            temp.append(first)
            temp.append(second)
            temp.append(third)
            temp.sort()
            if temp not in res:
                res.append(temp)

print(res)


# Optimal 2 pointer Approach

n = len(nums)
res = []

nums.sort()

for i in range(0,n):

    if i > 0 and nums[i] == nums[i-1]:
        continue

    j = i + 1
    k = n-1

    while(j < k):
        temp =[]

        total_sum = nums[i] + nums[j] + nums[k]

        if total_sum < 0:
            j += 1

        elif total_sum > 0:
            k -= 1

        else:
            temp.append(nums[i])
            temp.append(nums[j])
            temp.append(nums[k])
            
            res.append(temp)

            j += 1
            k -= 1

            while(j < k and nums[j] == nums[j-1]):
                j += 1

print(res)

