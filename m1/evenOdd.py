num = input("Enter a number: ")

if int(num) == 0:
    print(num, "is zero.")
elif int(num) % 2 == 0:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")
