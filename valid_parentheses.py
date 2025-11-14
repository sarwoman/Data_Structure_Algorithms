s = "({})["

stack = []

for i in range(0,len(s)):

    if s[i] in ["(","{","["]:
        stack.append(s[i])

    else:
        if len(stack) == 0:
            print("Invalid Parentheses")

        if ( stack[-1] == "(" and s[i] == ")" ) or ( stack[-1] == "{" and s[i] == "}" ) or ( stack[-1] == "[" and s[i] == "]" ) :
            stack.pop()

        else:
            print("Invalid Parentheses")    


if len(stack) == 0:
    print("valid parenthese")
else:
    print("Invalid parentheses")

 

