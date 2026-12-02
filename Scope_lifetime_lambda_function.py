x = 10

def show():
    global x
    x = 20
    y = 5
    print("Local variable:", y)
    print("Global variable:", x)

show()

square = lambda n: n*n
cube = lambda n: n*n*n
maximum = lambda a,b: max(a,b)
addition = lambda a,b: a+b

print("Square:", square(4))
print("Cube:", cube(3))
print("Maximum:", maximum(10,20))
print("Addition:", addition(5,5))