"""
========================================
  CIPHER TOOL — ENCRYPT & DECRYPT
  Sumedh's Personal Cybersecurity Project
========================================
Supports:
  1. Caesar Cipher  — shifts each letter by a fixed number
  2. Vigenère Cipher — uses a keyword to shift letters
  3. AES Cipher — Advanced Encryption Standard
  4. DES Cipher — Data Encryption Standard
  5. RSA Cipher — Rivest–Shamir–Adleman (Public-key)
"""

import base64
import hashlib
import sys

try:
    from Crypto.Cipher import AES, DES, PKCS1_OAEP
    from Crypto.PublicKey import RSA
    from Crypto.Util.Padding import pad, unpad
    HAS_PYCRYPTODOME = True
except ImportError:
    HAS_PYCRYPTODOME = False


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


def aes_encrypt(text, key_string):
    if not HAS_PYCRYPTODOME:
        raise RuntimeError("'pycryptodome' library is required for AES. Install via: pip install pycryptodome")
    key = hashlib.sha256(key_string.encode()).digest()
    cipher = AES.new(key, AES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), AES.block_size))
    iv = base64.b64encode(cipher.iv).decode('utf-8')
    ct = base64.b64encode(ct_bytes).decode('utf-8')
    return iv + ":" + ct


def aes_decrypt(ciphertext, key_string):
    if not HAS_PYCRYPTODOME:
        return "Error: 'pycryptodome' library is required for AES. Install via: pip install pycryptodome"
    try:
        iv_b64, ct_b64 = ciphertext.split(":")
        iv = base64.b64decode(iv_b64)
        ct = base64.b64decode(ct_b64)
        key = hashlib.sha256(key_string.encode()).digest()
        cipher = AES.new(key, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AES.block_size)
        return pt.decode('utf-8')
    except Exception as e:
        return f"Error: {str(e)}"


def des_encrypt(text, key_string):
    if not HAS_PYCRYPTODOME:
        raise RuntimeError("'pycryptodome' library is required for DES. Install via: pip install pycryptodome")
    key = hashlib.md5(key_string.encode()).digest()[:8]
    cipher = DES.new(key, DES.MODE_CBC)
    ct_bytes = cipher.encrypt(pad(text.encode(), DES.block_size))
    iv = base64.b64encode(cipher.iv).decode('utf-8')
    ct = base64.b64encode(ct_bytes).decode('utf-8')
    return iv + ":" + ct


def des_decrypt(ciphertext, key_string):
    if not HAS_PYCRYPTODOME:
        return "Error: 'pycryptodome' library is required for DES. Install via: pip install pycryptodome"
    try:
        iv_b64, ct_b64 = ciphertext.split(":")
        iv = base64.b64decode(iv_b64)
        ct = base64.b64decode(ct_b64)
        key = hashlib.md5(key_string.encode()).digest()[:8]
        cipher = DES.new(key, DES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), DES.block_size)
        return pt.decode('utf-8')
    except Exception as e:
        return f"Error: {str(e)}"


def rsa_generate_keys():
    if not HAS_PYCRYPTODOME:
        raise RuntimeError("'pycryptodome' library is required for RSA. Install via: pip install pycryptodome")
    key = RSA.generate(2048)
    private_key = key.export_key()
    public_key = key.publickey().export_key()
    return private_key.decode('utf-8'), public_key.decode('utf-8')


def rsa_encrypt(text, public_key_string):
    if not HAS_PYCRYPTODOME:
        return "Error: 'pycryptodome' library is required for RSA. Install via: pip install pycryptodome"
    try:
        recipient_key = RSA.import_key(public_key_string)
        cipher_rsa = PKCS1_OAEP.new(recipient_key)
        enc_data = cipher_rsa.encrypt(text.encode('utf-8'))
        return base64.b64encode(enc_data).decode('utf-8')
    except Exception as e:
        return f"Error: {str(e)}"


def rsa_decrypt(ciphertext, private_key_string):
    if not HAS_PYCRYPTODOME:
        return "Error: 'pycryptodome' library is required for RSA. Install via: pip install pycryptodome"
    try:
        private_key = RSA.import_key(private_key_string)
        cipher_rsa = PKCS1_OAEP.new(private_key)
        dec_data = cipher_rsa.decrypt(base64.b64decode(ciphertext))
        return dec_data.decode('utf-8')
    except Exception as e:
        return f"Error: {str(e)}"


def display_menu():
    print("\n" + "=" * 50)
    print("    🔒 SUMEDH'S CIPHER TOOL")
    print("=" * 50)
    print("  [1] Caesar Cipher — Encrypt")
    print("  [2] Caesar Cipher — Decrypt")
    print("  [3] Caesar Cipher — Brute Force")
    print("  [4] Vigenère Cipher — Encrypt")
    print("  [5] Vigenère Cipher — Decrypt")
    print("  [6] AES Cipher — Encrypt")
    print("  [7] AES Cipher — Decrypt")
    print("  [8] DES Cipher — Encrypt")
    print("  [9] DES Cipher — Decrypt")
    print("  [10] RSA Cipher — Generate Keys")
    print("  [11] RSA Cipher — Encrypt")
    print("  [12] RSA Cipher — Decrypt")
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

        elif choice in ["6", "7", "8", "9", "10", "11", "12"] and not HAS_PYCRYPTODOME:
            print("\n  ❌ 'pycryptodome' library is required for AES, DES, and RSA.")
            print("  Please install it by running: pip install pycryptodome\n")

        elif choice == "6":
            text = input("  Enter text to encrypt: ")
            key = input("  Enter password/key: ")
            encrypted = aes_encrypt(text, key)
            print(f"\n  ✅ Encrypted (AES): {encrypted}")

        elif choice == "7":
            text = input("  Enter ciphertext (IV:Data) to decrypt: ")
            key = input("  Enter password/key: ")
            decrypted = aes_decrypt(text, key)
            if decrypted.startswith("Error:"):
                print(f"  ❌ {decrypted}")
            else:
                print(f"\n  ✅ Decrypted: {decrypted}")

        elif choice == "8":
            text = input("  Enter text to encrypt: ")
            key = input("  Enter password/key: ")
            encrypted = des_encrypt(text, key)
            print(f"\n  ✅ Encrypted (DES): {encrypted}")

        elif choice == "9":
            text = input("  Enter ciphertext (IV:Data) to decrypt: ")
            key = input("  Enter password/key: ")
            decrypted = des_decrypt(text, key)
            if decrypted.startswith("Error:"):
                print(f"  ❌ {decrypted}")
            else:
                print(f"\n  ✅ Decrypted: {decrypted}")

        elif choice == "10":
            print("  Generating RSA-2048 keys... please wait.")
            priv, pub = rsa_generate_keys()
            print("\n  ✅ RSA Keys Generated!")
            print("\n  --- PUBLIC KEY ---")
            print(pub)
            print("\n  --- PRIVATE KEY ---")
            print(priv)
            print("  -------------------\n")

        elif choice == "11":
            text = input("  Enter text to encrypt: ")
            print("  Enter Public Key (PEM format, end with a blank line):")
            pub_lines = []
            while True:
                line = input()
                if not line.strip():
                    break
                pub_lines.append(line)
            pub_key = "\n".join(pub_lines)
            encrypted = rsa_encrypt(text, pub_key)
            if encrypted.startswith("Error:"):
                print(f"  ❌ {encrypted}")
            else:
                print(f"\n  ✅ Encrypted (RSA): {encrypted}")

        elif choice == "12":
            text = input("  Enter ciphertext to decrypt: ")
            print("  Enter Private Key (PEM format, end with a blank line):")
            priv_lines = []
            while True:
                line = input()
                if not line.strip():
                    break
                priv_lines.append(line)
            priv_key = "\n".join(priv_lines)
            decrypted = rsa_decrypt(text, priv_key)
            if decrypted.startswith("Error:"):
                print(f"  ❌ {decrypted}")
            else:
                print(f"\n  ✅ Decrypted: {decrypted}")

        else:
            print("  ❌ Invalid option. Please choose 0–12.")
