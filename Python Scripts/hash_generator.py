"""
========================================
  HASH GENERATOR
  Sumedh's Personal Cybersecurity Project
========================================
Generates cryptographic hashes using:
  - MD5
  - SHA-1
  - SHA-256
  - SHA-512
Also supports file hashing, hash comparison, and hash cracking.
"""

import hashlib
import hmac
import os


def hash_text(text, algorithm="all"):
    """Hash a given text string with one or all algorithms."""
    algorithms = {
        "md5":    hashlib.md5,
        "sha1":   hashlib.sha1,
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512,
    }
    encoded = text.encode("utf-8")
    if algorithm == "all":
        return {name: fn(encoded).hexdigest() for name, fn in algorithms.items()}
    algorithm = algorithm.lower()
    if algorithm not in algorithms:
        raise ValueError(f"Unsupported algorithm: {algorithm}. Choose from {list(algorithms.keys())}")
    return {algorithm: algorithms[algorithm](encoded).hexdigest()}


def hash_file(filepath, algorithm="sha256"):
    """Hash a file using the specified algorithm."""
    algorithms = {
        "md5":    hashlib.md5,
        "sha1":   hashlib.sha1,
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512,
    }
    algorithm = algorithm.lower()
    if algorithm not in algorithms:
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    h = algorithms[algorithm]()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def compare_hashes(hash1, hash2):
    """Securely compare two hashes using constant-time comparison."""
    return hmac.compare_digest(hash1.lower(), hash2.lower())


# ─── Built-in common password list for hash cracking ────────────
COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty", "abc123", "monkey",
    "1234567", "letmein", "trustno1", "dragon", "baseball", "iloveyou",
    "master", "sunshine", "ashley", "michael", "shadow", "123123",
    "654321", "superman", "qazwsx", "football", "password1", "password123",
    "batman", "login", "admin", "princess", "welcome", "solo",
    "1q2w3e4r", "passw0rd", "starwars", "1234", "12345", "123456789",
    "1234567890", "000000", "111111", "121212", "666666", "696969",
    "hello", "charlie", "donald", "loveme", "test", "root",
    "toor", "pass", "guest", "access", "secret", "god",
    "qwerty123", "aa123456", "abcd1234", "p@ssw0rd", "P@ssw0rd",
    "summer", "winter", "spring", "autumn", "january", "february",
    "computer", "internet", "hacker", "cyber", "security",
]


def detect_hash_type(hash_string):
    """Guess the hash algorithm based on length."""
    length = len(hash_string)
    types = {
        32: "md5",
        40: "sha1",
        64: "sha256",
        128: "sha512",
    }
    return types.get(length)


def crack_hash(target_hash, wordlist=None):
    """Attempt to crack a hash using a wordlist (dictionary attack)."""
    target_hash = target_hash.strip().lower()
    algo = detect_hash_type(target_hash)
    if not algo:
        return None, None, "Could not detect hash type. Supported: MD5 (32), SHA1 (40), SHA256 (64), SHA512 (128)."

    hash_fn = {
        "md5":    hashlib.md5,
        "sha1":   hashlib.sha1,
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512,
    }[algo]

    # Build word list
    words = list(COMMON_PASSWORDS)
    if wordlist and os.path.isfile(wordlist):
        with open(wordlist, "r", encoding="utf-8", errors="ignore") as f:
            words.extend(line.strip() for line in f if line.strip())

    # Generate common variations
    base_words = list(words)
    for word in base_words:
        words.append(word.upper())
        words.append(word.capitalize())
        words.append(word + "123")
        words.append(word + "!")
        words.append(word + "1")
        for year in ["2020", "2021", "2022", "2023", "2024", "2025"]:
            words.append(word + year)

    total = len(words)
    print(f"  ⏳ Trying {total} candidates with {algo.upper()}...")

    for i, word in enumerate(words):
        if hash_fn(word.encode("utf-8")).hexdigest() == target_hash:
            return word, algo, None
        if (i + 1) % 500 == 0:
            print(f"  ... checked {i + 1}/{total}", end="\r")

    return None, algo, "Not found in wordlist."


def print_hashes(hashes, title="Hash Results"):
    print(f"\n  {'=' * 60}")
    print(f"  {title}")
    print(f"  {'=' * 60}")
    for algo, value in hashes.items():
        print(f"  {algo.upper():<8}: {value}")
    print(f"  {'=' * 60}\n")


def display_menu():
    print("\n" + "=" * 50)
    print("    #️⃣  SUMEDH'S HASH GENERATOR")
    print("=" * 50)
    print("  [1] Hash a text string (all algorithms)")
    print("  [2] Hash a text string (choose algorithm)")
    print("  [3] Hash a file")
    print("  [4] Compare two hashes")
    print("  [5] Crack a hash (dictionary attack)")
    print("  [0] Exit")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Hashing keeps data safe. 🛡️\n")
            break

        elif choice == "1":
            text = input("  Enter text to hash: ")
            results = hash_text(text, "all")
            print_hashes(results, f"Hashes for: \"{text[:30]}{'...' if len(text) > 30 else ''}\"")

        elif choice == "2":
            text = input("  Enter text to hash: ")
            print("  Algorithms: md5, sha1, sha256, sha512")
            algo = input("  Choose algorithm: ").strip()
            try:
                results = hash_text(text, algo)
                print_hashes(results)
            except ValueError as e:
                print(f"  ❌ {e}")

        elif choice == "3":
            filepath = input("  Enter file path: ").strip().strip('"')
            print("  Algorithms: md5, sha1, sha256, sha512")
            algo = input("  Choose algorithm (default sha256): ").strip() or "sha256"
            try:
                result = hash_file(filepath, algo)
                print(f"\n  ✅ {algo.upper()} hash of file:")
                print(f"  {result}\n")
            except (ValueError, FileNotFoundError) as e:
                print(f"  ❌ {e}")

        elif choice == "4":
            h1 = input("  Enter first hash : ").strip()
            h2 = input("  Enter second hash: ").strip()
            if compare_hashes(h1, h2):
                print("\n  ✅ Hashes MATCH! The data is identical.\n")
            else:
                print("\n  ❌ Hashes DO NOT match. Data is different.\n")

        elif choice == "5":
            target = input("  Enter hash to crack: ").strip()
            if not target:
                print("  ❌ No hash provided.")
                continue
            detected = detect_hash_type(target)
            if detected:
                print(f"  🔍 Detected hash type: {detected.upper()} (length: {len(target)})")
            else:
                print(f"  ⚠️  Could not detect hash type (length: {len(target)})")
            wl = input("  Enter wordlist file path (or press Enter for built-in list): ").strip().strip('"')
            result, algo, error = crack_hash(target, wl if wl else None)
            if result:
                print(f"\n  ✅ CRACKED!")
                print(f"  Algorithm : {algo.upper()}")
                print(f"  Hash      : {target}")
                print(f"  Plaintext : {result}")
                print()
            elif error:
                print(f"\n  ❌ {error}")
                if algo:
                    print(f"  Algorithm : {algo.upper()}")
                print(f"  Tip: Try a larger wordlist for better results.\n")

        else:
            print("  ❌ Invalid option. Please choose 0–5.")
