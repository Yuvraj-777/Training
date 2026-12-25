# Only use of If Statement
no = int(input("Enter your fav no:- "))
if (no > 0):
  print("You Have Entered a Positive Number")

# Using If-else statetment
age = int(input("Enter your current ager:- "))
if (age >=18):
  print("You are age is above 18 and you are ELIGIBLE for driving ")
else:
  print("you are not eligible for Driving")

# using if-elif-else statetment
age = int(input("Enter your current ager:- "))
if (age <= 12):
  print("Child")
elif (age <= 19):
  print("Teenager")
elif (age <= 35):
  print("Young Adult")
else:
  print("Adult")