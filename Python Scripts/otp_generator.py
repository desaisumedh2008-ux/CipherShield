"""
========================================
  OTP GENERATOR & AUTHENTICATOR (TOTP / HOTP)
  Sumedh's Personal Cybersecurity Project
========================================
Implements RFC 6238 (TOTP: Time-Based One-Time Password)
and RFC 4226 (HOTP: HMAC-Based One-Time Password).
Compatible with Google Authenticator, Authy, Microsoft Authenticator, etc.
"""

import base64
import hashlib
import hmac
import secrets
import struct
import time
import urllib.parse


def generate_secret(length=32):
    """Generate a cryptographically secure Base32 secret key."""
    # Standard Base32 alphabet (A-Z, 2-7)
    base32_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
    return "".join(secrets.choice(base32_chars) for _ in range(length))


def _clean_base32_secret(secret):
    """Normalize and pad Base32 secret string."""
    clean = secret.strip().replace(" ", "").upper()
    missing_padding = len(clean) % 8
    if missing_padding != 0:
        clean += "=" * (8 - missing_padding)
    return clean


def hotp(secret, counter, digits=6):
    """
    Generate an HMAC-based One-Time Password (HOTP) per RFC 4226.
    
    :param secret: Base32 encoded secret key
    :param counter: Integer moving factor/counter
    :param digits: Number of digits in generated code (usually 6 or 8)
    :return: Formatted code string zero-padded
    """
    if digits not in (6, 8):
        raise ValueError("Digits must be 6 or 8.")
    if counter < 0:
        raise ValueError("Counter cannot be negative.")

    cleaned_secret = _clean_base32_secret(secret)
    try:
        key = base64.b32decode(cleaned_secret)
    except Exception as e:
        raise ValueError(f"Invalid Base32 secret: {e}")

    # Counter packed as 8-byte big-endian unsigned integer
    msg = struct.pack(">Q", counter)
    h = hmac.new(key, msg, hashlib.sha1).digest()

    # Dynamic truncation (RFC 4226 Section 5.4)
    offset = h[-1] & 0x0F
    code_int = (
        ((h[offset] & 0x7F) << 24)
        | ((h[offset + 1] & 0xFF) << 16)
        | ((h[offset + 2] & 0xFF) << 8)
        | (h[offset + 3] & 0xFF)
    )

    code = code_int % (10 ** digits)
    return str(code).zfill(digits)


def totp(secret, time_step=30, t=None, digits=6):
    """
    Generate a Time-based One-Time Password (TOTP) per RFC 6238.
    
    :param secret: Base32 encoded secret key
    :param time_step: Time step in seconds (default 30)
    :param t: Unix timestamp (default current time)
    :param digits: Number of digits in generated code
    :return: Formatted code string zero-padded
    """
    if t is None:
        t = time.time()
    counter = int(t // time_step)
    return hotp(secret, counter, digits=digits)


def time_remaining(time_step=30, t=None):
    """Return remaining seconds in current TOTP window."""
    if t is None:
        t = time.time()
    return time_step - int(t % time_step)


def verify_totp(token, secret, time_step=30, window=1, t=None, digits=6):
    """
    Verify a TOTP token with a drift tolerance window (default +/- 1 step).
    
    :param token: The code string to verify
    :param secret: Base32 encoded secret key
    :param time_step: Time step in seconds
    :param window: Allowed steps before/after current time
    :param t: Unix timestamp
    :param digits: Code digits length
    :return: True if valid, False otherwise
    """
    if t is None:
        t = time.time()
    current_counter = int(t // time_step)
    token_str = str(token).strip()

    for drift in range(-window, window + 1):
        expected = hotp(secret, current_counter + drift, digits=digits)
        if hmac.compare_digest(expected, token_str):
            return True
    return False


def get_provisioning_uri(secret, account_name="user@ciphershield", issuer="CipherShield"):
    """
    Build standard otpauth:// URI for QR code generation in authenticator apps.
    """
    clean_secret = secret.strip().replace(" ", "").upper()
    label = f"{issuer}:{account_name}"
    params = {
        "secret": clean_secret,
        "issuer": issuer,
        "algorithm": "SHA1",
        "digits": 6,
        "period": 30,
    }
    return f"otpauth://totp/{urllib.parse.quote(label)}?{urllib.parse.urlencode(params)}"


def display_menu():
    print("\n" + "=" * 55)
    print("    🔐  CIPHERSHIELD OTP & 2FA AUTHENTICATOR")
    print("=" * 55)
    print("  [1] Generate a new 2FA Secret Key")
    print("  [2] Get Current TOTP Code (Google Authenticator style)")
    print("  [3] Verify a TOTP 6-Digit Code")
    print("  [4] Generate HOTP (Counter-based code)")
    print("  [5] Get Authenticator Provisioning URI (for QR codes)")
    print("  [0] Exit")
    print("=" * 55)


if __name__ == "__main__":
    current_secret = generate_secret()
    print(f"\n  ℹ️  Generated session secret: {current_secret}")

    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Keep your 2FA keys secure. 🛡️\n")
            break

        elif choice == "1":
            current_secret = generate_secret()
            uri = get_provisioning_uri(current_secret)
            print(f"\n  ✅ New Secret Generated: {current_secret}")
            print(f"  🔗 Provisioning URI: {uri}")

        elif choice == "2":
            sec = input(f"  Enter secret (press Enter for current: {current_secret[:8]}...): ").strip()
            secret_to_use = sec if sec else current_secret
            try:
                code = totp(secret_to_use)
                rem = time_remaining()
                print(f"\n  🔑 Current TOTP Code: {code}")
                print(f"  ⏳ Window expires in: {rem} seconds (Step: 30s)")
            except ValueError as e:
                print(f"\n  ❌ Error: {e}")

        elif choice == "3":
            sec = input(f"  Enter secret (press Enter for current: {current_secret[:8]}...): ").strip()
            secret_to_use = sec if sec else current_secret
            code = input("  Enter 6-digit code to verify: ").strip()
            try:
                is_valid = verify_totp(code, secret_to_use)
                if is_valid:
                    print("\n  ✅ SUCCESS: Valid 2FA Token! Authentication approved.")
                else:
                    print("\n  ❌ FAILED: Invalid or expired token.")
            except ValueError as e:
                print(f"\n  ❌ Error: {e}")

        elif choice == "4":
            sec = input(f"  Enter secret (press Enter for current: {current_secret[:8]}...): ").strip()
            secret_to_use = sec if sec else current_secret
            counter_str = input("  Enter counter (integer >= 0): ").strip()
            try:
                counter = int(counter_str)
                code = hotp(secret_to_use, counter)
                print(f"\n  🔢 HOTP Code for Counter {counter}: {code}")
            except (ValueError, Exception) as e:
                print(f"\n  ❌ Error: {e}")

        elif choice == "5":
            sec = input(f"  Enter secret (press Enter for current): ").strip()
            secret_to_use = sec if sec else current_secret
            account = input("  Enter account identifier (default user@ciphershield): ").strip() or "user@ciphershield"
            uri = get_provisioning_uri(secret_to_use, account_name=account)
            print(f"\n  🔗 Provisioning URI (paste into QR generator):\n  {uri}\n")

        else:
            print("\n  ❌ Invalid option. Please select 0–5.")
