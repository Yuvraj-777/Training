# Creating List

bike = ["bmw","Ktm","Kawasaki","Ducati"]
print(bike)

# multiple differetn data type
my_list = ["Yuvraj", 22, True]
print(my_list)

# list method use
name = "Yuvraj"
letter = list(name)
print(letter)

# accessing iteams in the list using index
print(bike[0])
print(bike[1])
print(bike[-1])

# Modifying list
fruit = ["banana","mango","grapes"]
print(fruit)
fruit[1] = "kiwi"
print(fruit)

# list slicing
print(bike[1:3])
print(bike[1:])
print(bike[:3])
print(bike[::2])

# nested list and accesing values from that list
students = [
    ["Yuvraj", 22, 85],
    ["Rahul", 21, 90],
    ["Aman", 23, 78]
]

print(students[0])
print(students[0][0])
print(students[1][2])