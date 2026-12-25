# Using od flow control statement

no = int(input("Enter your age:- "))

for i in range(no):
  if i % 2 == 0:
    pass
  if i == 5:
    continue
  if i == no-1:
    break

  print(i)


