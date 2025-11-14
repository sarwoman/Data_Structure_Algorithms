string1 = "Ac3?e3c&a"

i1 = 0
i2 = len(string1) - 1

palindrome = True

while(i1 <= i2):

    if  not (string1[i1].isalnum()):
        i1 += 1
        continue
    
    if not (string1[i2].isalnum()):
        i2 -= 1
        continue

    if string1[i1].lower() != string1[i2].lower():
        palindrome = False
        break
    i1 += 1
    i2 -= 1


if palindrome == True:
    print(f"{string1} is palindromic.")
else:
    print(f"{string1} is not palindromic.")


