try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    result = a / b
    print("Division:", result)
except ValueError:
    print("Error: please enter valid numbers.")
except ZeroDivisionError:
    print("Error: cannot divide by zero.")