num = 3456

count = 0
total_sum = 0
digits = []

while(num > 0):
    last_digit = num % 10
    count += 1
    total_sum += last_digit
    digits.append(last_digit)
    num = num // 10

print(digits)
print(count)
print(total_sum)


# Armstrong number ( sum of cubes of digit is equal to the number)

n = 100

new_no = n
total_cube_sum = 0

while(new_no > 0):
    last_digit = new_no % 10
    total_cube_sum += last_digit ** 3
    new_no = new_no // 10

if total_cube_sum == n:
    print(f"{n} is a Armstrong no.")
else:
    print(f"{n} is not an Armstrong no.")

# Reverse a number

number = 1234
reverse_num = 0

while(number > 0):
    last_digit = number % 10
    reverse_num = (reverse_num *10) + last_digit
    number = number // 10

print("REVERSE NUMBER="+str(reverse_num))