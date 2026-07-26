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
Also supports file hashing and hash comparison.
"""

import hashlib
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
    return hashlib.compare_digest(hash1.lower(), hash2.lower())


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

        else:
            print("  ❌ Invalid option. Please choose 0–4.")
