name = input("Enter full name: ")
email = input("Enter email: ")
mobile = input("Enter mobile number: ")

parts = name.split()

print("First Name:", parts[0])
print("Last Name:", parts[-1])
print("Reverse Name:", name[::-1])

e = email.split("@")
print("Username:", e[0])
print("Domain:", e[1])

print("Last 4 digits:", mobile[-4:])

print("Student Name: {}".format(name))
print(f"Email: {email}")
print("Mobile:", mobile)

print("First character:", name[0])
print("Last character:", name[-1])