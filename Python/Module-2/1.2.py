# Nested Condition
username = "Yuvraj"
password = "Yuvraj123"

if username == "Yuvraj":
  if password == "Yuvraj123":
    print("Login Successfull")
  else:
    print("Incorrect Password")
else:
  print("Invalid Username")

# Flattern Nested Condition

age = 22
has_id = True
has_Ticket = True

if age >=18 and has_id and has_Ticket:
  print("Entry allowed")