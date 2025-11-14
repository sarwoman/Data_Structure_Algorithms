x = 2
n = -10

if n < 0:
    binForm = abs(n)
else:
    binForm = n

ans = 1
while(binForm > 0):
    if binForm % 2 == 1:
        ans *= x
    
    x *= x
    binForm = binForm // 2

if n < 0:
    ans = 1/ans
    print(float(ans))
else:
    print(float(ans))