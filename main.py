import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def input_float(prompt: str) -> float:
    while True:
        raw = input(prompt)
        try:
            return float(raw)
        except ValueError:
            print(f"❌ '{raw}' is not a valid number. Please try again.")

def input_operation() -> str:
    valid = " ".join(operations.keys())
    while True:
        op = input(f"Pick an operation ({valid}): ").strip()
        if op in operations:
            return op
        print(f"❌ '{op}' is not a valid operation. Enter one of: {valid}")

def calculator():
    print(art.logo)

    while True:
        num1 = input_float("What is the first number?: ")

        while True:
            for symbol in operations:
                print(symbol)
            operation_symbol = input_operation()
            num2 = input_float("What is the next number?: ")

            try:
                answer = operations[operation_symbol](num1, num2)
            except ZeroDivisionError:
                print("❌ Division by zero is not allowed. Please enter a different next number.")
                continue

            print(f"{num1} {operation_symbol} {num2} = {answer}")

            choice = input(
                f"Type 'y' to continue calculating with {answer}, "
                f"'n' to start a new calculation, or 'q' to quit: "
            ).strip().lower()

            if choice == "y":
                num1 = answer
            elif choice == "n":
                print("\n" * 20)
                break
            elif choice == "q":
                print("Goodbye 👋")
                return
            else:
                print("❌ Invalid choice. Starting a new calculation.")
                print("\n" * 2)
                break

calculator()
