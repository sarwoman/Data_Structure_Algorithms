nums = [1,2,3,4]

# Brute Force 0(n^2)

ans = []

for i in range(0,len(nums)):
    product = 1
    for j in range(0,len(nums)):
        if j == i:
            continue

        product *= nums[j]

    ans.append(product)

print(ans)

# Optimal Approach 0(n)

prefix_product = [1] * len(nums)

suffix_product = [1] * len(nums)

for i in range(1,len(nums)):
    prefix_product[i] = prefix_product[i-1] * nums[i-1]


for j in range(len(nums)-2,-1,-1):
    suffix_product[j] = suffix_product[j+1] * nums[j+1]

print(prefix_product)
print(suffix_product)

ans = [1] * len(nums)

for k in range(0,len(nums)):
    ans[k] = prefix_product[k] * suffix_product[k]

print(ans)


# Most optimal Solution with 0(1) space and 0(n) Time complexity

ans = [1] * len(nums)

for i in range(1,len(nums)):
    ans[i] = ans[i-1] * nums[i-1]

suffix = 1

for j in range(len(nums)-2,-1,-1):
    suffix *= nums[j+1]
    ans[j] *= suffix

print(ans)