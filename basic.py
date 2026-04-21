# Basic Python Program

def greet(name):
    print("Hello, " + name)

def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        print("Cannot divide by zero")
    else:
        return a / b

# Main
greet("Student")

result = add(5, 3)
print("Sum:", result)

division = divide(10, 2)
print("Division:", division)
