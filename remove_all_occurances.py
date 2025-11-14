s1 = "abcabcabcab"
part = "abc"


while( len(s1) > 0 and s1.find(part) != -1 ):

    s1 = s1.replace(part,"",1)

print(s1)
