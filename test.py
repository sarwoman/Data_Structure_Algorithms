num = 10

def change(a):

    global num
    num = a
    while(num > 0):
        num = num // 10
    
    print("The value of number inside function is "+str(num))

change(num)
print("The value of number outside function is "+str(num))

import copy
a = [1,2,3,4]
b = a.copy()
def change_list(a):
    a.remove(4)
    
    print("List inside function is"+str(a))

change_list(b)
print("List outside function is"+str(a))
print("List outside function is"+str(b))

nums = [3,6,5,4,2]

res = nums + nums

print(res)

s="abcd"

s = s.replace(s[0],"")

print(s)


