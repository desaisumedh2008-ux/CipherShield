"""
========================================
  PASSWORD BREACH CHECKER (HIBP API)
  Sumedh's Personal Cybersecurity Project
========================================
Checks whether a password has been compromised in known data breaches
using Troy Hunt's "Have I Been Pwned" (HIBP) Pwned Passwords API.

Security & Privacy:
  - Uses k-Anonymity model.
  - The password itself is NEVER transmitted over the network.
  - Only the first 5 characters of the SHA-1 hash (the prefix) are sent.
  - The API returns all hashes sharing that 5-character prefix (~thousands).
  - The match against the remaining 35 characters is performed LOCALLY on your machine.
"""

import hashlib
import sys
import urllib.error
import urllib.request


HIBP_API_URL = "https://api.pwnedpasswords.com/range/{prefix}"
USER_AGENT = "CipherShield-Cybersecurity-Toolkit"


def sha1_hash(text):
    """Compute SHA-1 hash of string in uppercase hex."""
    # HIBP's k-anonymity API requires SHA-1; it is not used for password storage.
    return hashlib.sha1(text.encode("utf-8")).hexdigest().upper()  # nosec


def split_hash(sha1_hex):
    """Split 40-character SHA-1 hex string into prefix (5) and suffix (35)."""
    clean = sha1_hex.strip().upper()
    if len(clean) != 40:
        raise ValueError(f"Expected 40-char SHA-1 hex string, got {len(clean)}")
    return clean[:5], clean[5:]


def parse_range_response(response_text, target_suffix):
    """
    Search HIBP range API response text for target suffix.
    
    Response format:
        SUFFIX:COUNT
        SUFFIX:COUNT
    
    :return: int count of breaches (0 if not found)
    """
    target = target_suffix.strip().upper()
    for line in response_text.splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        suffix, count_str = line.split(":", 1)
        if suffix.strip().upper() == target:
            try:
                return int(count_str.strip())
            except ValueError:
                return 0
    return 0


def check_password_breach(password, timeout=10):
    """
    Check if password appears in Have I Been Pwned breaches.
    
    :param password: The plaintext password string
    :param timeout: Network timeout in seconds
    :return: dict with keys:
             - pwned (bool)
             - count (int)
             - prefix (str)
             - sha1 (str)
             - error (str or None)
    """
    if not password:
        return {
            "pwned": False,
            "count": 0,
            "prefix": "",
            "sha1": "",
            "error": "Password cannot be empty.",
        }

    full_hash = sha1_hash(password)
    prefix, suffix = split_hash(full_hash)
    url = HIBP_API_URL.format(prefix=prefix)

    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Add-Padding": "true"}
    )

    try:
        # The URL is built from the fixed HTTPS HIBP endpoint above.
        with urllib.request.urlopen(req, timeout=timeout) as response:  # nosec B310
            text = response.read().decode("utf-8", errors="replace")
            count = parse_range_response(text, suffix)
            return {
                "pwned": count > 0,
                "count": count,
                "prefix": prefix,
                "sha1": full_hash,
                "error": None,
            }
    except urllib.error.URLError as e:
        return {
            "pwned": False,
            "count": 0,
            "prefix": prefix,
            "sha1": full_hash,
            "error": f"Network error contacting HIBP API: {e}",
        }
    except Exception as e:
        return {
            "pwned": False,
            "count": 0,
            "prefix": prefix,
            "sha1": full_hash,
            "error": f"Unexpected error: {e}",
        }


def display_menu():
    print("\n" + "=" * 55)
    print("    🔍  CIPHERSHIELD PASSWORD BREACH CHECKER")
    print("=" * 55)
    print("  Uses k-Anonymity to check if a password has been leaked.")
    print("  Your password NEVER leaves this device.")
    print("=" * 55)


if __name__ == "__main__":
    display_menu()
    while True:
        pwd = input("\n  Enter password to check (or type 'exit' to quit): ")
        if pwd.lower() == "exit":
            print("\n  Goodbye! Stay safe online. 🛡️\n")
            break

        if not pwd:
            print("  ⚠️ Please enter a password.")
            continue

        print("  ⏳ Querying HIBP via k-anonymity (transmitting hash prefix only)...")
        res = check_password_breach(pwd)

        if res["error"]:
            print(f"  ❌ Error: {res['error']}")
        elif res["pwned"]:
            print(f"\n  🚨 ALERT: Compromised Password!")
            print(f"  This password has appeared in {res['count']:,} data breaches.")
            print(f"  SHA-1: {res['sha1']}")
            print(f"  Transmitted Prefix: {res['prefix']}***** (35 chars checked locally)")
            print(f"  Recommendation: NEVER use this password on any account!")
        else:
            print(f"\n  ✅ GOOD NEWS: No breaches detected!")
            print(f"  This password was not found in known HIBP breach databases.")
            print(f"  SHA-1: {res['sha1']}")
            print(f"  Prefix queried: {res['prefix']}*****")
