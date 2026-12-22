# Check if palindrome or not

ipt = input("Enter your text:- ").lower()

if (ipt == ipt[::-1]):
  print("Its a Palindrome")
else:
  print("Not a Palindrome")