# Iterative way

a = 0
b = 1

n = 3

if n==0 or n==1:
    print(n)

for i in range(1,n):
    c = a+b
    a = b
    b = c

print(c) 

# Recursive way

def fibonacci(n):

    if n == 0 or n == 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(3))



