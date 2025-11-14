num = 23

# check the number is prime or not
import math

#print(int(math.sqrt(num)))

flag = 0

for i in range(2,int(math.sqrt(num))+1):

    if num % i == 0:
        flag = 1
        print(f"{num} is not a prime number")
        break

if flag == 0:
    print(f"{num} is a prime number")


# Total number of prime number in the range 1 to n

n = 50

# set all numbers from 0 to n as True

isPrime = [True]*(n+1)

j = 2
prime_numbers = []

while(j < n):

    if isPrime[j]:
        prime_numbers.append(j)

    k = j*2

    while(k < n):
        isPrime[k] = False
        k = k + j

    j += 1

print("Prime NUmbers="+str(prime_numbers))
print("Number of Prime Numbers="+str(len(prime_numbers)))

    
