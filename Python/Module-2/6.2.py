# Operations in set
a = {1,2,3,4,5,6,7,8}
b = {12,13,4,5,10,7,1,9}

# union of set - combine both set
print(a | b)
print(a.union(b))

# intersection of set - comman elements
print(a & b)
print(a.intersection(b))

# difference in set - element in  first set but not in second
print(a.difference(b))
print(a - b)

# symmeetric difference  - elment in either set but not in both
print(a.symmetric_difference(b))
print(a ^ b)