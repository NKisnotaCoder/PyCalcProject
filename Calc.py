print("WELCOME TO PyCalc")
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
op = input("Choose an operation (add, sub, mul, div, exp, all): ").strip().lower()


operations = op.replace(",", " ").split()


if "exp" in operations or "all" in operations:
    choice = input("Which number should be raised? (a or b): ").strip().lower()

for operation in operations:
    if operation == "add" or operation == "all":
        print("Addition:", a + b)

    if operation == "sub" or operation == "all":
        print("Subtraction:", abs(a - b))

    if operation == "mul" or operation == "all":
        print("Multiplication:", a * b)

    if operation == "div" or operation == "all":
        if b != 0:
            print("Division:", a / b)
        else:
            print("Invalid input: division by zero.")

    if operation == "exp" or operation == "all":
        if choice == "a":
            print(f"{a} raised to the power of {b} is:", a ** b)
        elif choice == "b":
            print(f"{b} raised to the power of {a} is:", b ** a)
        else:
            print("Invalid choice. Please enter 'a' or 'b'.")
