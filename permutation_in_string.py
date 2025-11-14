s1 = "ab"
s2 ="eidacooo"

length = 26

freq = [0] * length

for i in range(0,len(s1)):
    index = ord(s1[i]) - ord('a')
    freq[index] += 1

windSize = len(s1)
flag = 0

for i in range(0,len(s2)):
    windIndex = 0
    index = i
    windFreq = [0]*26

    while(windIndex < windSize and index < len(s2)):
        windFreq[ord(s2[index])-ord('a')] += 1
        windIndex += 1
        index += 1

    if freq == windFreq:
        flag = 1
        print("Permutation exists")

if flag == 0:
    print("Permutation doesn't exist")

