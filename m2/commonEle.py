import random 
size = random.randint(5, 142)
num1 = [random.randint(1, 1000) for i in range(size)]
num2 = [random.randint(1, 1000) for i in range(size)]
common = list(set(num1) & set(num2))
print("Numbers in List 1:", num1)
print("Numbers in List 2:", num2)
print("Common Elements:", common)