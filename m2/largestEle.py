import random 
size = random.randint(5, 142)
nums = [random.randint(1, 1000) for i in range(size)]
print("Numbers:", nums)
print("Largest Element:", max(nums))