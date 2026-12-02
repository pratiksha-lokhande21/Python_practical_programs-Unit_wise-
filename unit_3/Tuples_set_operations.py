t = (101, 102, 103, 104)

print("Tuple:", t)
print("Indexing:", t[0])
print("Slicing:", t[1:3])
print("Concatenation:", t + (105,))

a = {101, 102, 103, 104}
b = {103, 104, 105, 106}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)
print("Symmetric Difference:", a ^ b)

print("Subset:", a.issubset(b))
print("Superset:", a.issuperset(b))

a.add(107)
print("After Add:", a)

a.remove(107)
print("After Remove:", a)

squares = {x*x for x in range(1, 11) if x % 2 == 0}
print("Even Squares:", squares)