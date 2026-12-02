emp = {
    101: {"name": "Rahul", "department": "IT", "salary": 30000},
    102: {"name": "Priya", "department": "HR", "salary": 40000},
    103: {"name": "Amit", "department": "IT", "salary": 25000}
}

print("Employee Details:", emp)

emp[104] = {
    "name": "Neha",
    "department": "Sales",
    "salary": 50000
}

emp[101]["salary"] = 35000

del emp[103]

print("Keys:", emp.keys())
print("Values:", emp.values())
print("Items:", emp.items())

eid = int(input("Enter employee ID: "))

if eid in emp:
    print("Employee Found:", emp[eid])
else:
    print("Employee Not Found")

high = {
    k: v for k, v in emp.items()
    if v["salary"] > 30000
}

print("Employees earning above 30000:", high)