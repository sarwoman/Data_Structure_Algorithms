heights = [1,8,6,2,5,4,8,3,7]

# Brute Force

max_area = 0

for i in range(0,len(heights)):

    for j in range(i+1,len(heights)):

        width = j - i
        height = min(heights[j],heights[i])

        max_area = max(max_area,width*height)

print(max_area)

# Optimal 2 pointer Approach 0(n)

start = 0
end = len(heights) - 1

max_water = 0

while(start < end):

    width = end - start
    height = min(heights[start],heights[end])

    area = width * height

    max_water = max(max_water,area)

    if heights[start] <= heights[end]:
        start += 1
    else:
        end -= 1

print(max_water)

