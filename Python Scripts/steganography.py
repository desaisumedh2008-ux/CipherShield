"""
========================================
  TEXT STEGANOGRAPHY TOOL
  Sumedh's Personal Cybersecurity Project
========================================
Hides secret messages inside innocent-looking cover text
using zero-width Unicode characters (invisible to the human eye).

Technique:
  - Zero-Width Space (U+200B)     → binary 0
  - Zero-Width Non-Joiner (U+200C)→ binary 1
  Each character of the secret is encoded in 8-bit binary.
"""

# Invisible Unicode characters used as binary carriers
ZERO_BIT = "\u200B"   # Zero-Width Space     → 0
ONE_BIT  = "\u200C"   # Zero-Width Non-Joiner→ 1
SEPARATOR = "\u200D"  # Zero-Width Joiner    → char separator


def text_to_binary(text):
    """Convert a text string to a binary string using UTF-8 byte encoding."""
    return "".join(format(b, "08b") for b in text.encode("utf-8"))


def binary_to_text(binary):
    """Convert a binary string back to text using UTF-8 byte decoding."""
    byte_chunks = [int(binary[i:i+8], 2) for i in range(0, len(binary), 8) if len(binary[i:i+8]) == 8]
    return bytes(byte_chunks).decode("utf-8", errors="replace")


def encode_message(cover_text, secret_message):
    """
    Hide a secret message inside cover text using zero-width characters.
    The hidden data is inserted after the first word of the cover text.
    """
    if not cover_text.strip():
        raise ValueError("Cover text cannot be empty.")
    if not secret_message:
        raise ValueError("Secret message cannot be empty.")

    # Build the hidden payload
    binary = text_to_binary(secret_message)
    hidden = SEPARATOR  # marks start
    for bit in binary:
        hidden += ONE_BIT if bit == "1" else ZERO_BIT
    hidden += SEPARATOR  # marks end

    # Insert after the first word
    words = cover_text.split(" ", 1)
    if len(words) == 1:
        stego_text = words[0] + hidden
    else:
        stego_text = words[0] + hidden + " " + words[1]

    return stego_text


def decode_message(stego_text):
    """
    Extract hidden message from steganographic text.
    Returns the secret message or None if no hidden message found.
    """
    if SEPARATOR not in stego_text:
        return None

    start = stego_text.find(SEPARATOR)
    end = stego_text.find(SEPARATOR, start + 1)
    if start == -1 or end == -1 or start == end:
        return None

    payload = stego_text[start + 1:end]
    binary = ""
    for char in payload:
        if char == ONE_BIT:
            binary += "1"
        elif char == ZERO_BIT:
            binary += "0"

    if not binary:
        return None

    try:
        return binary_to_text(binary)
    except Exception:
        return None


def display_menu():
    print("\n" + "=" * 50)
    print("    🛡️  SUMEDH'S STEGANOGRAPHY TOOL")
    print("=" * 50)
    print("  [1] Hide a secret message in text")
    print("  [2] Reveal a hidden message from text")
    print("  [3] Demo — encode then decode example")
    print("  [0] Exit")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Your secrets are safe. 🤫\n")
            break

        elif choice == "1":
            print("\n  Enter your COVER text (the innocent-looking message):")
            cover = input("  Cover: ")
            secret = input("  Enter SECRET message to hide: ")
            try:
                stego = encode_message(cover, secret)
                print("\n  ✅ Steganographic text created!")
                print("  (Copy the text below — it looks normal but contains your secret)\n")
                print(f"  OUTPUT: {stego}\n")
                print(f"  Visible length : {len(cover)} chars")
                print(f"  Actual length  : {len(stego)} chars")
                print(f"  Hidden payload : {len(stego) - len(cover)} zero-width chars\n")
            except ValueError as e:
                print(f"\n  ❌ {e}\n")

        elif choice == "2":
            print("\n  Paste the steganographic text below:")
            stego = input("  Text: ")
            secret = decode_message(stego)
            if secret:
                print(f"\n  🔓 Hidden message found: {secret}\n")
            else:
                print("\n  ℹ️  No hidden message detected in this text.\n")

        elif choice == "3":
            cover  = "This is a perfectly normal message that reveals nothing."
            demo_message = "Example hidden message"
            stego  = encode_message(cover, demo_message)
            decoded = decode_message(stego)
            print(f"\n  🔧 DEMO")
            print(f"  Cover text  : {cover}")
            print(f"  Secret msg  : {demo_message}")
            print(f"  Stego text  : {stego}")
            print(f"  Decoded back: {decoded}")
            print(f"  Match       : {'✅ YES' if decoded == demo_message else '❌ NO'}\n")

        else:
            print("  ❌ Invalid option. Please choose 0–3.")
