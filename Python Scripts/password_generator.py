"""
========================================
  PASSWORD GENERATOR
  Sumedh's Personal Cybersecurity Project
========================================
Generates cryptographically secure passwords.
"""

import string
import secrets


def generate_password(length=16, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    """Generate a random password based on specified constraints."""
    char_set = ""
    if use_upper:
        char_set += string.ascii_uppercase
    if use_lower:
        char_set += string.ascii_lowercase
    if use_digits:
        char_set += string.digits
    if use_symbols:
        char_set += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    if length < 1:
        raise ValueError("Password length must be at least 1.")

    if not char_set:
        raise ValueError("At least one character type must be selected.")

    # Ensure at least one of each selected type is included
    password = []
    if use_upper:
        password.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        password.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        password.append(secrets.choice(string.digits))
    if use_symbols:
        password.append(secrets.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))

    # If requested length is shorter than the number of selected categories,
    # sample exactly `length` items from the picked categories
    if length < len(password):
        secrets.SystemRandom().shuffle(password)
        password = password[:length]
    else:
        # Fill the rest up to requested length
        while len(password) < length:
            password.append(secrets.choice(char_set))

    # Shuffle the password list to ensure randomness
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def display_menu():
    print("\n" + "=" * 50)
    print("    🔑 SUMEDH'S PASSWORD GENERATOR")
    print("=" * 50)
    print("  [1] Generate a strong password (Default: 16 chars, All types)")
    print("  [2] Generate custom password")
    print("  [0] Exit")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Stay secure. 🔐\n")
            break
        elif choice == "1":
            pwd = generate_password()
            print("\n  [+] Generated password. It is kept private.")
        elif choice == "2":
            try:
                length = int(input("  Length (min 4): "))
                if length < 4:
                    print("  [!] Length must be at least 4.")
                    continue
                
                upper = input("  Include Uppercase? (y/n): ").strip().lower() == 'y'
                lower = input("  Include Lowercase? (y/n): ").strip().lower() == 'y'
                digits = input("  Include Digits? (y/n): ").strip().lower() == 'y'
                symbols = input("  Include Symbols? (y/n): ").strip().lower() == 'y'

                try:
                    pwd = generate_password(length, upper, lower, digits, symbols)
                    print("\n  [+] Generated password. It is kept private.")
                except ValueError as e:
                    print(f"\n  [!] Error: {e}")
            except ValueError:
                print("\n  [!] Invalid input. Please enter a valid number for length.")
        else:
            print("\n  [!] Invalid choice.")
