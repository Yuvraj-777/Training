# First 10 fibonacci numbers using while loop

a = 0
b = 1
count = 0

while count < 10:
  print(a, end=" ")
  a, b = b, a+b
  count += 1