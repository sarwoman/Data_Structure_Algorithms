Arr = "    Hello     World   "

New_Arr = Arr.split()

print(New_Arr)

s1 = " ".join(New_Arr[::-1])

print(s1)

# Reverse words in strings without using extra space like split() as above

Arr = Arr.strip()
s1 = ""
res = ""
count = 0
for j in range(len(Arr)-1,-1,-1):
    if Arr[j] == " ":
        count += 1
        if count == 1:
            res += "".join(s1[::-1]) + " "
            s1 = ""
        else:
            s1 = ""
        
    elif Arr[j] != " ":
        s1 += Arr[j]
        count = 0

print(res+s1[::-1])