def checkPalindrome(str):
    length = len(str)
    for i in range(int(length/2)):
        if str[i] != str[length-1-i]:
            return False
    return True

str = input("Enter a string: ")
if checkPalindrome(str):
    print(str, "is a palindrome.")
else:
    print(str, "is not a palindrome.")