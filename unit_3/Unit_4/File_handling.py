f = open("student.txt", "w")
f.write("Name: Rahul\n")
f.write("Roll No: 101\n")
f.close()

f = open("student.txt", "r")
print("File Contents:")
print(f.read())
f.close()

f = open("student.txt", "a")
f.write("Name: Priya\n")
f.write("Roll No: 102\n")
f.close()

f = open("student.txt", "r")
print("After Append:")

for line in f:
    print(line, end="")

f.close()