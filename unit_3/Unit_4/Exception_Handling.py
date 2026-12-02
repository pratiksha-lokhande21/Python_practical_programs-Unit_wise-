try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Division:", a / b)

    lst = [10, 20, 30]
    print("List element:", lst[5])

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter valid number")

except IndexError:
    print("Invalid list index")

else:
    print("No exception occurred")

finally:
    print("Program completed")

try:
    age = int(input("Enter age: "))
    if age < 18:
        raise Exception("Age must be 18 or above")
    print("Eligible")
except Exception as e:
    print(e)