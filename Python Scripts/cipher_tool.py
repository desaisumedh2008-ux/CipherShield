"""
========================================
  CIPHER TOOL — ENCRYPT & DECRYPT
  Sumedh's Personal Cybersecurity Project
========================================
Supports:
  1. Caesar Cipher  — shifts each letter by a fixed number
  2. Vigenère Cipher — uses a keyword to shift letters
"""


def caesar_encrypt(text, shift):
    """Encrypt text using Caesar cipher."""
    shift = shift % 26
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(text, shift):
    """Decrypt text using Caesar cipher."""
    return caesar_encrypt(text, -shift)


def vigenere_encrypt(text, key):
    """Encrypt text using Vigenère cipher."""
    key = key.lower()
    key_filtered = [c for c in key if c.isalpha()]
    if not key_filtered:
        raise ValueError("Key must contain at least one alphabetic character.")
    result = []
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key_filtered[key_index % len(key_filtered)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


def vigenere_decrypt(text, key):
    """Decrypt text using Vigenère cipher."""
    key = key.lower()
    key_filtered = [c for c in key if c.isalpha()]
    if not key_filtered:
        raise ValueError("Key must contain at least one alphabetic character.")
    result = []
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key_filtered[key_index % len(key_filtered)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base - shift) % 26 + base))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


def brute_force_caesar(ciphertext):
    """Brute-force all 25 Caesar shifts."""
    print("\n  Brute-force Caesar Decryption:")
    print("  " + "-" * 40)
    for shift in range(1, 26):
        decrypted = caesar_decrypt(ciphertext, shift)
        print(f"  Shift {shift:2d}: {decrypted}")
    print()


def display_menu():
    print("\n" + "=" * 50)
    print("    🔒 SUMEDH'S CIPHER TOOL")
    print("=" * 50)
    print("  [1] Caesar Cipher — Encrypt")
    print("  [2] Caesar Cipher — Decrypt")
    print("  [3] Caesar Cipher — Brute Force")
    print("  [4] Vigenère Cipher — Encrypt")
    print("  [5] Vigenère Cipher — Decrypt")
    print("  [0] Exit")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Keep your messages secret. 🔐\n")
            break

        elif choice == "1":
            text = input("  Enter text to encrypt: ")
            try:
                shift = int(input("  Enter shift value (1-25): "))
                encrypted = caesar_encrypt(text, shift)
                print(f"\n  ✅ Encrypted: {encrypted}")
            except ValueError:
                print("  ❌ Invalid shift value.")

        elif choice == "2":
            text = input("  Enter text to decrypt: ")
            try:
                shift = int(input("  Enter shift value (1-25): "))
                decrypted = caesar_decrypt(text, shift)
                print(f"\n  ✅ Decrypted: {decrypted}")
            except ValueError:
                print("  ❌ Invalid shift value.")

        elif choice == "3":
            text = input("  Enter ciphertext to brute-force: ")
            brute_force_caesar(text)

        elif choice == "4":
            text = input("  Enter text to encrypt: ")
            key  = input("  Enter keyword: ")
            try:
                encrypted = vigenere_encrypt(text, key)
                print(f"\n  ✅ Encrypted: {encrypted}")
            except ValueError as e:
                print(f"  ❌ Error: {e}")

        elif choice == "5":
            text = input("  Enter text to decrypt: ")
            key  = input("  Enter keyword: ")
            try:
                decrypted = vigenere_decrypt(text, key)
                print(f"\n  ✅ Decrypted: {decrypted}")
            except ValueError as e:
                print(f"  ❌ Error: {e}")

        else:
            print("  ❌ Invalid option. Please choose 0–5.")
