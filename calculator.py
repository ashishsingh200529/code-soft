def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Oops! You can't divide by zero."
    return x / y

def welcome_message():
    print("---------------------------------")
    print("🎉 Welcome to the Simple Calculator! 🎉")
    print("Let's do some math.")
    print("---------------------------------")

welcome_message()

while True:
    try:
        num1 = float(input("\nEnter your first number: "))
        num2 = float(input("And your second number: "))
    except ValueError:
        print("\n🤔 Hmm, that doesn't look like a number. Please enter only digits.")
        continue

    print("\nWhat would you like to do?")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    choice = input("Enter the number for your choice: ")

    if choice == '1':
        result = add(num1, num2)
        print(f"\n✨ Result: {num1} + {num2} = {result}")
    elif choice == '2':
        result = subtract(num1, num2)
        print(f"\n✨ Result: {num1} - {num2} = {result}")
    elif choice == '3':
        result = multiply(num1, num2)
        print(f"\n✨ Result: {num1} * {num2} = {result}")
    elif choice == '4':
        result = divide(num1, num2)
        print(f"\n✨ Result: {result}")
    else:
        print("\nInvalid choice! Please select a valid option (1, 2, 3, or 4).")
        continue

    next_calculation = input("\nWant to do another calculation? (yes/no): ").lower()
    if next_calculation != "yes":
        print("\nThanks for using the calculator. Goodbye! 👋")
        break2
        