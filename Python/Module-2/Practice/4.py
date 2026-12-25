# find the largest element in the list

# 1st method

no = [11,22,33,99,55,66,77,88]

no.sort()
print(no[-1])

# 2nd method
largest = no[0]

for num in no:
  if num > largest:
    largest = num

print(largest)