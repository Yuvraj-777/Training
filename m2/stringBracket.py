str = ["(", "[", "{", "}", "]", ")",")"]
def checkBrackets(str):
    for i in range(len(str)):
        if str[i] == "(" or str[i] == "[" or str[i] == "{":
            str.append(str[i])
        else:
            last = str.pop()
            if last == "(" and str[i] != ")":
                return False
                break
            elif last == "[" and str[i] != "]":
                return False
                break
            elif last == "{" and str[i] != "}":
                return False
                break
    return True

balanced = checkBrackets(str)
if balanced:
    print("Balanced")
else:
    print("Not Balanced")