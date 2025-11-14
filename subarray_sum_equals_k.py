Arr = [9,4,20,3,10,5]

# Brute Force 0(n^2)

target = 33
count = 0

for i in range(0,len(Arr)):
    total_sum = 0
    for j in range(i,len(Arr)):
        total_sum += Arr[j]

        if total_sum == target:
            count += 1

print(count)


# Optimal Solution

nums = [9,4,20,3,10,5]
n = len(nums)
prefixSum = []
total = 0
d1 = {}

prefixSum.append(nums[0])


for i in range(1,n):

    prefixSum.append(prefixSum[i-1] + nums[i])

for j in range(0,n):
    if prefixSum[j] == target:
        total += 1

    value = prefixSum[j] - target

    if value in d1:
        total += d1[value]

    if prefixSum[j] not in d1:
        d1[prefixSum[j]] = 1
    else:
        d1[prefixSum[j]] += 1

print(total)

