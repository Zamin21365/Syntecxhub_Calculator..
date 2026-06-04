# ============================================
# PROJECT 1: Simple Calculator
# Syntecxhub Internship — Zamin Ali
# ============================================

# --- CALCULATION FUNCTIONS ---

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


# --- GET NUMBER FROM USER ---

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Invalid input! Please enter a number.")


# --- GET OPERATOR FROM USER ---

def get_operator():
    valid = ['+', '-', '*', '/']
    while True:
        op = input("  Enter operator (+, -, *, /): ").strip()
        if op in valid:
            return op
        print("  Invalid operator! Use +, -, *, /")


# --- PERFORM CALCULATION ---

def calculate(a, op, b):
    if op == '+': return add(a, b)
    if op == '-': return subtract(a, b)
    if op == '*': return multiply(a, b)
    if op == '/': return divide(a, b)


# --- MAIN MENU ---

def main():
    print("=" * 40)
    print("   SIMPLE CALCULATOR — Syntecxhub")
    print("=" * 40)

    while True:
        print("\n  MENU:")
        print("  1. New Calculation")
        print("  2. Exit")

        choice = input("\n  Choose (1 or 2): ").strip()

        if choice == '1':
            print("\n--- New Calculation ---")
            a  = get_number("  Enter first number : ")
            op = get_operator()
            b  = get_number("  Enter second number: ")

            result = calculate(a, op, b)

            print(f"\n  Result: {a} {op} {b} = {result}")
            print("-" * 30)

        elif choice == '2':
            print("\n  Goodbye! — Zamin Ali\n")
            break
        else:
            print("  Please choose 1 or 2.")


# --- RUN PROGRAM ---
if __name__ == "__main__":
    main()
