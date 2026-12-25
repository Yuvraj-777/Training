# find the second largest number
no = [10,11,12,13,14,15]

largest = -1
second_largest = -1

for num in no:
  if num > largest:
    second_largest = largest
    largest = num
  elif largest > num > second_largest:
    second_largest = num

print(second_largest)