import addition
import subtraction
import multiplication
import division

print("Select operation:")
print("  1. Addition")
print("  2. Subtraction")
print("  3. Multiplication")
print("  4. Division")

choice = input("Enter choice (1/2/3/4): ").strip()

if choice not in ("1", "2", "3", "4"):
    print("Error: invalid choice.")
else:
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print(f"Result: {a} + {b} = {addition.add(a, b)}")
        elif choice == "2":
            print(f"Result: {a} - {b} = {subtraction.subtract(a, b)}")
        elif choice == "3":
            print(f"Result: {a} * {b} = {multiplication.multiply(a, b)}")
        elif choice == "4":
            print(f"Result: {a} / {b} = {division.divide(a, b)}")

    except ValueError:
        print("Error: please enter valid numbers.")
    except ZeroDivisionError as e:
        print(f"Error: {e}")
