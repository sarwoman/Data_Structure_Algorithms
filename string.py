# String Reversal

arr = "sarwajeet"
n = len(arr)

A = arr[::-1]

for i in range(n-1,-1,-1):
    print(arr[i])

print(A)


B=["h","e","l","l","o"]
n = len(B)
index1 = 0
index2 = n-1

while(index1 <= index2):
    B[index1],B[index2] = B[index2],B[index1]
    index1 += 1
    index2 -= 1

print(B)



s1 = "daabcbaabcbc"
part = "abcde"

index = s1.find(part)

print(f"substring {part} is found at index {index}")

c = ord('b') - ord('a')
print(c)