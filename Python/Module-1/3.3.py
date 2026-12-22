# Implicit Tyoe Conversion in Python
a = 10
b = 1.1
c = a + 2j
# Priority Complex -> Float -> Int
print("Between Int and Float", a + b)
print("Between Float and complext", b + c)
print("Between Int and Complex", a + c)

# Explicity or Type Casting in Python
a1 = "22"
b1 = 22
c1 = 1.1

print("String to Int Conversion",int(a1),type(int(a1)))
print("Int to String Conversion",str(b1),type(str(b1)))
print("Int to Float Conversion",float(b1),type(float(b1)))
print("Float to Int Conversion",int(c1),type(int(c1)))

# Type()
print(type(a))
# isinstance()
print(isinstance(a, int))