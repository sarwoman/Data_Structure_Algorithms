Arr = [5,2,11,7,15]
target = 9

#Brute Force Method with O(n^2) Complexity
res = []
res_index = []
for i in range(0,len(Arr)):
    first = Arr[i]
    for j in range(i+1,len(Arr)):
        second = Arr[j]
        if first + second == target:
            res.append(first)
            res.append(second)
            res_index.append(i)
            res_index.append(j)

print(f"{target} is found at {res_index} index and numbers are {res}" )

# Better Approach O(nlogn) using sorting

new_sorted_list = sorted(Arr)

print(new_sorted_list)

start = 0
end = len(new_sorted_list)-1

result_list = []
while(start <= end):
    if new_sorted_list[start] + new_sorted_list[end] == target:
        result_list.append(new_sorted_list[start])
        result_list.append(new_sorted_list[end])
        break
    elif new_sorted_list[start] + new_sorted_list[end] > target:
        end -= 1
    else:
        start += 1


result_index = []
result_index.append(Arr.index(result_list[0]))
result_index.append(Arr.index(result_list[1]))

print(f"{target} is found at {result_index} with {result_list} numbers" )


# Optimal Approach using dictionary/map/hashing

d1 = {}

final_result = []
final_index = []

for i in range(0,len(Arr)):
    first = Arr[i]
    second = target-first

    if second not in d1:
        d1[first] = i
    else:
        final_result.append(first)
        final_result.append(second)
        final_index.append(i)
        final_index.append(d1[second])
        break

print(f"{target} is found at {final_index} with {final_result} numbers" )
