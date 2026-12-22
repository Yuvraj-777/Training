# CLI calculator


print("===== CLI Calculator =====")

while True:
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        if operator == "+":
            print("Result:", num1 + num2)
        elif operator == "-":
            print("Result:", num1 - num2)
        elif operator == "*":
            print("Result:", num1 * num2)
        elif operator == "/":
            if num2 == 0:
                print("Cannot divide by zero")
                continue
            print("Result:", num1 / num2)
        else:
            print("Invalid operator")
            continue

        choice = input("Continue? (yes/no): ").lower()

        if choice != "yes":
            print("Calculator closed")
            break

    except ValueError:
        print("Invalid input. Enter numbers only.")
