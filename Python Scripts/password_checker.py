"""
========================================
  PASSWORD STRENGTH CHECKER
  Sumedh's Personal Cybersecurity Project
========================================
Checks password strength based on:
  - Length
  - Character variety (upper, lower, digits, symbols)
  - Entropy calculation
  - Common password detection
"""

import re
import math
import os

# Load common passwords from the Data folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMON_PASSWORDS_FILE = os.path.join(BASE_DIR, "Data", "common_passwords.txt")


def load_common_passwords():
    """Load a list of common passwords from file."""
    try:
        with open(COMMON_PASSWORDS_FILE, "r", encoding="utf-8", errors="ignore") as f:
            return set(line.strip().lower() for line in f if line.strip())
    except FileNotFoundError:
        return set()


def calculate_entropy(password):
    """Calculate password entropy in bits."""
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 32
    if pool == 0 or len(password) == 0:
        return 0
    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


def check_password_strength(password):
    """
    Analyze password strength and return a detailed report.
    Returns: dict with score, label, entropy, and suggestions
    """
    common_passwords = load_common_passwords()
    score = 0
    suggestions = []

    # --- Length Check ---
    length = len(password)
    if length < 6:
        suggestions.append("❌ Password is too short. Use at least 8 characters.")
    elif length < 8:
        score += 1
        suggestions.append("⚠️  Password is short. Aim for 12+ characters.")
    elif length < 12:
        score += 2
        suggestions.append("💡 Consider using 12+ characters for better security.")
    elif length < 16:
        score += 3
    else:
        score += 4

    # --- Character Variety ---
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_symbol = bool(re.search(r"[^a-zA-Z0-9]", password))

    if not has_lower:
        suggestions.append("❌ Add lowercase letters (a-z).")
    else:
        score += 1

    if not has_upper:
        suggestions.append("❌ Add uppercase letters (A-Z).")
    else:
        score += 1

    if not has_digit:
        suggestions.append("❌ Add numbers (0-9).")
    else:
        score += 1

    if not has_symbol:
        suggestions.append("❌ Add special symbols (!@#$%^&*).")
    else:
        score += 2

    # --- Short Password Cap ---
    if length < 6:
        score = min(score, 2)

    # --- Common Password Check ---
    if password.lower() in common_passwords:
        score = 0
        suggestions.insert(0, "🚫 This is a very common password! Change it immediately.")

    # --- Repeated Characters Check ---
    if re.search(r"(.)\1{2,}", password):
        score = max(0, score - 1)
        suggestions.append("⚠️  Avoid repeating the same character 3+ times.")

    # --- Sequential Patterns ---
    sequences = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl"]
    for seq in sequences:
        for i in range(len(seq) - 2):
            if seq[i:i+3] in password.lower():
                score = max(0, score - 1)
                suggestions.append("⚠️  Avoid sequential patterns (abc, 123, qwerty).")
                break

    # --- Strength Label ---
    entropy = calculate_entropy(password)
    if score <= 2:
        label = "🔴 Very Weak"
    elif score <= 4:
        label = "🟠 Weak"
    elif score <= 6:
        label = "🟡 Moderate"
    elif score <= 8:
        label = "🟢 Strong"
    else:
        label = "💚 Very Strong"

    if not suggestions:
        suggestions.append("✅ Excellent! Your password is very strong.")

    return {
        "password": password,
        "score": score,
        "max_score": 10,
        "label": label,
        "entropy_bits": entropy,
        "length": length,
        "has_lowercase": has_lower,
        "has_uppercase": has_upper,
        "has_digits": has_digit,
        "has_symbols": has_symbol,
        "suggestions": suggestions,
    }


def print_report(result):
    """Print a formatted password strength report."""
    print("\n" + "=" * 50)
    print("      PASSWORD STRENGTH REPORT")
    print("=" * 50)
    print(f"  Password  : {'*' * len(result['password'])}")
    print(f"  Strength  : {result['label']}")
    print(f"  Score     : {result['score']} / {result['max_score']}")
    print(f"  Entropy   : {result['entropy_bits']} bits")
    print(f"  Length    : {result['length']} characters")
    print("-" * 50)
    print("  Character Analysis:")
    print(f"    Lowercase  : {'✅' if result['has_lowercase'] else '❌'}")
    print(f"    Uppercase  : {'✅' if result['has_uppercase'] else '❌'}")
    print(f"    Digits     : {'✅' if result['has_digits'] else '❌'}")
    print(f"    Symbols    : {'✅' if result['has_symbols'] else '❌'}")
    print("-" * 50)
    print("  Suggestions:")
    for s in result["suggestions"]:
        print(f"    {s}")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    print("\n🔐 SUMEDH'S PASSWORD STRENGTH CHECKER")
    print("Type 'quit' to exit.\n")
    while True:
        pwd = input("Enter password to check: ")
        if pwd.lower() == "quit":
            print("Goodbye! Stay secure. 🛡️")
            break
        result = check_password_strength(pwd)
        print_report(result)
