try:
    def multiply(x, y):
        return x * y
    def divide(x, y):
        return x / y
    def add(x, y):
        return x + y
    def subtract(x, y):
        return x - y
    
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation= input("Multiply, Divide, Add, Subtract: ")
    if operation == "Multiply":
        print(multiply(num1, num2))
    elif operation == "Divide":
        print(divide(num1, num2))
    elif operation == "Add":
        print(add(num1, num2))
    elif operation == "Subtract":
        print(subtract(num1, num2))
    
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
