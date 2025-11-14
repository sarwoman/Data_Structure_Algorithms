a = 20
b = 28

HCF = 1

for i in range(1,min(a,b)+1):

    if a % i == 0 and b % i == 0:
        HCF = i

if a == 0:
    HCF = b
elif b == 0:
    HCF = a
elif a == b:
    HCF = a

print("HCF="+str(HCF))

# Using Euclid's Algorithm

def HCF(a,b):
    while(a > 0 and b > 0):

        if ( a > b ):
            a = a % b
        else:
            b = b % a

    if a == 0:
        return b
    else:
        return a
    
hcf = HCF(a,b)
print("hcf="+str(hcf))
lcm = (a*b)//hcf
print("lcm="+str(lcm))

