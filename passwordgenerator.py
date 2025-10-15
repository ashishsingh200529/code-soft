import random
import string

def show_welcome_message():
    """Displays a friendly welcome message to the user."""
    print("--- 🔐 Welcome to the Secure Password Generator! 🔐 ---")
    print("Let's create a strong, random password for you.")

def get_user_preferences():
    """Gets the desired length and complexity from the user, with validation."""
    while True:
        try:
            length_str = input("\nHow long should the password be? (e.g., 12): ")
            length = int(length_str)
            if length <= 0:
                print("Please enter a positive number for the length.")
                continue
            break
        except ValueError:
            print("That doesn't look like a number. Please try again.")

    print("\nNext, choose the complexity:")
    print("  1. Letters only (easy to remember)")
    print("  2. Letters & Numbers (strong)")
    print("  3. Letters, Numbers & Symbols (very strong)")
    
    while True:
        choice = input("Enter your choice (1, 2, or 3): ")
        if choice in ["1", "2", "3"]:
            break
        else:
            print("Invalid input! Please enter 1, 2, or 3.")
            
    return length, choice

def generate_password(length, complexity_choice):
    """Generates a password based on the user's preferences."""
    if complexity_choice == "1":
        character_pool = string.ascii_letters
        print("\nGenerating a password with letters...")
    elif complexity_choice == "2":
        character_pool = string.ascii_letters + string.digits
        print("\nGenerating a password with letters and numbers...")
    else: # Handles choice "3"
        # Using a specific set of symbols is often better than all of string.punctuation
        safe_symbols = "!@#$%^&*"
        character_pool = string.ascii_letters + string.digits + safe_symbols
        print("\nGenerating a password with letters, numbers, and symbols...")

    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password

# --- Main Program Flow ---
show_welcome_message()

while True:
    password_length, password_choice = get_user_preferences()
    new_password = generate_password(password_length, password_choice)

    print("\n-------------------------------------------")
    print(f"✨ Your new secure password is: {new_password}")
    print("-------------------------------------------")
    print("Remember to store it in a safe place, like a password manager!")

    again = input("\nWant to generate another password? (yes/no): ").lower()
    if again != 'yes':
        print("\nStay secure! Goodbye. 👋")
        break