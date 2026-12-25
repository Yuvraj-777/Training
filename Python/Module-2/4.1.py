# Creating Tuple

laptop = ["Lenovo", "Hp", "Asus", "Msi", "Acer"]
print(laptop)
print(type(laptop))

# with different data types
os = ["debian","ubuntu","fedora",True,67]
print(os,type(os))

# important rule
a = (10)

b = (10,)

print(type(a))
print(type(b))

# ACCESING TUPLES
fruits = ("apiii", "aam", "banana", "Ornge")

print(fruits[0])
print(fruits[2])
print(fruits[-1])

# Slicing in Tuple
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])
print(numbers[:3])
print(numbers[::2])
print(numbers[::-1])

# Operations in the tuple
# Concatination
a = (10, 20, 30)
b = (4, 5, 6)

result = a + b

print(result)

# repetition
a = (10, 20)

print(a * 3)

# memebership
fruits = ("Apple", "Mango", "Banana")

print("Apple" in fruits)
print("Orange" not in fruits)

# lenth in tuple
numbers = (10, 20, 30, 40)

print(len(numbers))

# count and index in tuple
numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))
print(numbers.index(30))