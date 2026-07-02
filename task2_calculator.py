"""
CodSoft Python Internship - Task 2
CALCULATOR
Author: Vivek
"""

def add(a, b):       return a + b
def subtract(a, b):  return a - b
def multiply(a, b):  return a * b
def divide(a, b):
    if b == 0:
        return None
    return a / b
def modulus(a, b):
    if b == 0:
        return None
    return a % b
def power(a, b):     return a ** b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠ Please enter a valid number.\n")

def main():
    print("\n" + "=" * 40)
    print("      🔢 CodSoft Calculator")
    print("=" * 40)

    operations = {
        "1": ("+",  "Addition",       add),
        "2": ("-",  "Subtraction",    subtract),
        "3": ("*",  "Multiplication", multiply),
        "4": ("/",  "Division",       divide),
        "5": ("%",  "Modulus",        modulus),
        "6": ("**", "Power",          power),
    }

    while True:
        print("\n  Select Operation:")
        for key, (sym, name, _) in operations.items():
            print(f"  {key}. {name:15} ({sym})")
        print("  7. Exit\n")

        choice = input("  Enter choice (1-7): ").strip()

        if choice == "7":
            print("\n  👋 Thanks for using the Calculator!\n")
            break

        if choice not in operations:
            print("  ⚠ Invalid choice.\n")
            continue

        sym, name, func = operations[choice]

        num1 = get_number("  Enter first number : ")
        num2 = get_number("  Enter second number: ")

        result = func(num1, num2)

        print("\n" + "-" * 40)
        if result is None:
            print("  ❌ Error: Division/Modulus by zero is undefined!")
        else:
            # Clean display: remove .0 for whole numbers
            r_str = int(result) if result == int(result) else result
            n1_str = int(num1) if num1 == int(num1) else num1
            n2_str = int(num2) if num2 == int(num2) else num2
            print(f"  ✅ {n1_str} {sym} {n2_str} = {r_str}")
        print("-" * 40)

        again = input("\n  Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  👋 Goodbye!\n")
            break

if __name__ == "__main__":
    main()
