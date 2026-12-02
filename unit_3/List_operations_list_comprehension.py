n = int(input("Enter number of elements: "))
lst = []

for i in range(n):
    x = int(input("Enter number: "))
    lst.append(x)

print("List:", lst)

lst.insert(1, 50)
print("After insert:", lst)

lst.remove(50)
print("After remove:", lst)

lst.append(60)
lst.extend([70, 80])
print("After append and extend:", lst)

lst.pop()
print("After pop:", lst)

print("Ascending:", sorted(lst))
print("Descending:", sorted(lst, reverse=True))

print("Maximum:", max(lst))
print("Minimum:", min(lst))
print("Sum:", sum(lst))

print("Concatenation:", lst + [90, 100])
print("Repetition:", lst * 2)
print("Indexing:", lst[0])
print("Membership:", 10 in lst)

print("Even:", [x for x in lst if x % 2 == 0])
print("Odd:", [x for x in lst if x % 2 != 0])
print("Squares:", [x*x for x in lst])

lst.sort()
print("Sort:", lst)

lst.reverse()
print("Reverse:", lst)