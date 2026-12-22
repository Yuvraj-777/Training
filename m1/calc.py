num1 = num2 = res = 0.0
try: 
    num1 = float(input("Enter first number: "))
    operation = input("Enter operation (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    match operation:
        case "+":
            res = num1 + num2
        case "-":
            res = num1 - num2
        case "*":
            res = num1 * num2
        case "/":
            if(num2 == 0):
                print("Division by zero is not allowed.")
                exit()
            res = num1 / num2
        case _:
            print("Invalid operation. Please enter a valid operation (+, -, *, /).")
            exit()
    print(f"Result: {res}")
except ValueError:
    print("Invalid input. Please enter valid numbers.")
    exit()

while(True):
    op = input("Do you want to continue? (y/n): ")
    if(op == "y"):
        a = res
        operation = input("Which operation to perform on the last result? (+, -, *, /): ")
        b = float(input("Enter the next: "))
        match operation:
            case "+":
                res = a + b
            case "-":
                res = a - b
            case "*":
                res = a * b
            case "/":
                if(b == 0):
                    print("Division by zero is not allowed.")
                    exit()
                res = a / b
            case _:
                print("Invalid operation. Please enter a valid operation (+, -, *, /).")
                exit()
        print(f"Result: {res}")
    elif(op == "n"):
        print("Exiting the calculator.")
        break
    