"""
========================================
  ENCODER & DECODER
  Sumedh's Personal Cybersecurity Project
========================================
Encodes and decodes text using Base64 and URL encoding.
"""

import base64
import urllib.parse

def base64_encode(text):
    """Encodes a string to Base64."""
    text_bytes = text.encode("utf-8")
    encoded_bytes = base64.b64encode(text_bytes)
    return encoded_bytes.decode("utf-8")

def base64_decode(text):
    """Decodes a Base64 string."""
    try:
        decoded_bytes = base64.b64decode(text)
        return decoded_bytes.decode("utf-8")
    except Exception as e:
        return f"[!] Decoding error: {str(e)}"

def url_encode(text):
    """Encodes a string to URL format."""
    return urllib.parse.quote(text)

def url_decode(text):
    """Decodes a URL encoded string."""
    return urllib.parse.unquote(text)

def display_menu():
    print("\n" + "=" * 50)
    print("    🔄 SUMEDH'S ENCODER & DECODER")
    print("=" * 50)
    print("  [1] Base64 Encode")
    print("  [2] Base64 Decode")
    print("  [3] URL Encode")
    print("  [4] URL Decode")
    print("  [0] Exit")
    print("=" * 50)

if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Keep your data safe. 🛡️\n")
            break
        elif choice == "1":
            text = input("  Enter text to encode: ")
            print(f"\n  [+] Base64 Encoded: {base64_encode(text)}")
        elif choice == "2":
            text = input("  Enter Base64 to decode: ")
            print(f"\n  [+] Base64 Decoded: {base64_decode(text)}")
        elif choice == "3":
            text = input("  Enter text to encode: ")
            print(f"\n  [+] URL Encoded: {url_encode(text)}")
        elif choice == "4":
            text = input("  Enter URL encoded text to decode: ")
            print(f"\n  [+] URL Decoded: {url_decode(text)}")
        else:
            print("\n  [!] Invalid choice.")
