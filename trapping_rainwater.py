height = [4,2,0,3,2,5]

# Using extra space

lmax = [-1]*len(height)
rmax = [-1]*len(height)

lmax[0] = height[0]
rmax[len(height)-1] = height[-1]

for j in range(1,len(height)):
    lmax[j] = max(lmax[j-1],height[j])

for j in range(len(height)-2,-1,-1):
    rmax[j] = max(rmax[j+1],height[j])

res = 0

for j in range(0,len(height)):
    res += min(lmax[j],rmax[j]) - height[j]

print(res)

# Using no extra space(taking lmax and rmax as variable instead of list)

l = 0
r = len(height)-1
lmax = 0
rmax = 0
res = 0

while(l < r):

    lmax = max(lmax,height[l])
    rmax = max(rmax,height[r])

    if lmax < rmax:
        res += lmax - height[l]
        l += 1
    else:
        res += rmax - height[r]
        r -= 1

print(res)
