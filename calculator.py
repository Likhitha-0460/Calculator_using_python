
# ─────────────────────────────────────────────
#   Command-Line Calculator  |  Python Basics
# ─────────────────────────────────────────────

def calculator():
    print("=" * 40)
    print("       COMMAND-LINE CALCULATOR")
    print("=" * 40)
    print("Operations:")
    print("  +  →  Addition")
    print("  -  →  Subtraction")
    print("  *  →  Multiplication")
    print("  /  →  Division")
    print("=" * 40)

    # ── Get user input ──────────────────────
    try:
        num1 = float(input("\nEnter first number  : "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        num2 = float(input("Enter second number : "))
    except ValueError:
        print("\n[ERROR] Invalid number entered. Please enter numeric values.")
        return

    # ── Perform operation using if-else ─────
    if operator == "+":
        result = num1 + num2
        operation_name = "Addition"

    elif operator == "-":
        result = num1 - num2
        operation_name = "Subtraction"

    elif operator == "*":
        result = num1 * num2
        operation_name = "Multiplication"

    elif operator == "/":
        if num2 == 0:
            print("\n[ERROR] Division by zero is not allowed!")
            return
        result = num1 / num2
        operation_name = "Division"

    else:
        print(f"\n[ERROR] Unknown operator '{operator}'. Use one of: +  -  *  /")
        return

    # ── Display result ──────────────────────
    print("\n" + "=" * 40)
    print(f"  Operation : {operation_name}")
    print(f"  {num1} {operator} {num2} = {result}")
    print("=" * 40)


# ── Run calculator in a loop ────────────────
if __name__ == "__main__":
    while True:
        calculator()
        again = input("\nDo another calculation? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nGoodbye! 👋")
            break
