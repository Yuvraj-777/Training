# Methods in set

moves = {"kick", "punches", "dodge", "defend", "charge"}

# add elements in set
moves.add("high kick")
print(moves)

# remove element in set - it also raises keyerror
moves.remove("charge")
print(moves)

# discard element in set - it doesn't give keyerror like remove
moves.discard("defend")
print(moves)

# clear removes everything from the set
moves.clear()
print(moves)

# frozen set - A frozenset is an immutable version of a set.
numbers = frozenset([10, 20, 30, 40])

print(numbers)
print(type(numbers))

# set oepration supported
A = frozenset([1, 2, 3, 4])
B = frozenset([3, 4, 5, 6])

print(A | B)
print(A & B)
print(A - B)
print(A ^ B)

# error if modifying
# numbers.add(50)