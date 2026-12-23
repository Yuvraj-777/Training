import random 
size = random.randint(5, 142)
maax = secMax = 0
nums = []
for i in range(size):
    num = random.randint(1, 1000)
    nums.append(num)
    if num > maax:
        secMax = maax
        maax = num
    elif num > secMax and num != maax:
        secMax = num
print("Numbers:", nums)
print("Second Largest Element:", secMax, "Largest Element:", maax)