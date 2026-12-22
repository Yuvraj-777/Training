# Basic print Statement

print("Hello World")

# Print statement with separator
print("Hello", "World", 'Yuvraj', "Here")
# Custom Seperator
print("Hello", "World", 'Yuvraj', "Here", sep="-")

# end Parameter default value is "\n"
print("Hellow")
print("Heloo")

# Custom end
print("Hello", end="@")
print("Hello")

# file parameter print the output oputside the console it usuually print in a file
f = open("output.txt", "w")
print('HELLO WORLD', file=f)