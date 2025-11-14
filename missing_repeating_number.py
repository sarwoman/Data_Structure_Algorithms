a = [[9,1,7],[8,9,2],[3,4,6]]

my_list = []

for item in a:
    my_list.extend(item)

print(my_list)

n = len(my_list)

d1 = {}
for i in range(0,len(my_list)):
    if my_list[i] not in d1:
        d1[my_list[i]] = 1
    else:
        repeated_no = my_list[i]
        break

print(repeated_no)


total_sum = 0
for i in range(0,len(my_list)):
    total_sum += my_list[i]

print(total_sum)

actual_sum = (n) * (n+1) // 2

print(actual_sum)


missing_no = actual_sum - (total_sum-repeated_no)

res = []
res.append(repeated_no)
res.append(missing_no)

print(res)

