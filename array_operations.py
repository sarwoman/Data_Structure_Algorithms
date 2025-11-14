
import math

list_of_numbers = [23,56,3,0,25,-13,99]

minimum_number = math.inf
maximum_number = float('-inf')

print(type(minimum_number))
print(type(maximum_number))

# Smallest Number in list

minimum_index = math.inf
maximum_index = -math.inf

for index in range(0,len(list_of_numbers)):

    if list_of_numbers[index] < minimum_number:
        minimum_number = list_of_numbers[index]
        minimum_index = index

# Largest Number in list

for index in range(0,len(list_of_numbers)):

    if list_of_numbers[index] > maximum_number:
        maximum_number = list_of_numbers[index]
        maximum_index = index


print(f"Minimum Number is {minimum_number}")
print(f"Maximum Number is {maximum_number}")

print(f"Index of Minimum Number is {minimum_index}")
print(f"Index of Maximum Number is {maximum_index}")

print(min(90,-23))
print(max(list_of_numbers))

# Using Enumerate 

for index,value in enumerate(list_of_numbers):
    print(index,value)


# Reverse an Array

#list_of_numbers = list_of_numbers[::-1]

start = 0
end = len(list_of_numbers)-1

while(start < end):

    swap = list_of_numbers[start]
    list_of_numbers[start] = list_of_numbers[end]
    list_of_numbers[end] = swap

    start += 1
    end -= 1
    
print(list_of_numbers)


# Frequency of elements in list

list1 = [5,2,1,1,3,4,3,3,5]

d1 = {}

for i in range(0,len(list1)):

    if list1[i] in d1:
        d1[list1[i]] += 1
    else:
        d1[list1[i]] = 1

print(d1)

# Unique elements in list

res = list(dict.fromkeys(list1))

print(res)

res = []

for item in list1:
    if item not in res:
        res.append(item)

print(res)

# Print all subarray in a list

list2 = [3,-4,5,4,-1,7,-8]

max_sum = -math.inf

for i in range(0,len(list2)):
    for j in range(i,len(list2)):
        print(list2[i:j+1])

    print()

# Print Maximum Subarray Sum in a list

for i in range(0,len(list2)):

    curr_sum = 0

    for j in range(i,len(list2)):

        curr_sum += list2[j]
        max_sum = max(curr_sum,max_sum)


print(f"Maximum Subarray Sum is {max_sum}")

# Kadane Algorithm to find Maximum Subarray Sum in a list

curr_sum = 0
max_sum = -math.inf

for i in range(0,len(list2)):

    curr_sum += list2[i]
    max_sum = max(curr_sum,max_sum)

    if curr_sum < 0:
        curr_sum = 0

print(f"Maximum Subarray Sum is {max_sum}")


# Return all pairs in a list

list3 = [2,7,11,15]

for i in range(0,len(list3)):
    for j in range(i+1,len(list3)):
        print(list3[i],list3[j])

    print()

# Check if Pair Sum is equal to Target in a sorted list

target = 26
start = 0
end = len(list3) - 1

while start < end :

    if list3[start] + list3[end] < target:
        start += 1
    elif list3[start] + list3[end] > target:
        end -= 1
    elif list3[start] + list3[end] == target:
        print(start,end)
        break
    

# Majority Element in a list

list4 = [1,2,2,2,1]

list4.sort()

print(list4)

#list5 = sorted(list4)

#print(list5)
#print(list4)

freq = 1
ans = list4[0]

for i in range(1,len(list4)):
    if list4[i] == list4[i-1]:
        freq += 1

    else:
        freq = 1
        ans = list4[i]

    if freq > len(list4) // 2:
            print(ans)
            break
    
# Moore's Voting Algorithm to find Majority Element

list5 = [1,4,3,4,4]

freq = 0
ans = 0

for i in range(0,len(list5)):
    if freq == 0:
        ans = list5[i]

    if ans == list5[i]:
        freq +=1

    else:
        freq -= 1

print(ans)