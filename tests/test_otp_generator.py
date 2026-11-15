"""
Tests for otp_generator.py
Includes RFC 4226 reference test vectors.
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from otp_generator import (
    generate_secret,
    hotp,
    totp,
    verify_totp,
    time_remaining,
    get_provisioning_uri,
)


class TestOtpGenerator(unittest.TestCase):

    # RFC 4226 Appendix D Test Vectors
    # Secret = "12345678901234567890" in ASCII -> Base32: "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
    RFC_SECRET = "GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ"
    RFC_HOTP_VECTORS = [
        (0, "755224"),
        (1, "287082"),
        (2, "359152"),
        (3, "969429"),
        (4, "338314"),
        (5, "254676"),
        (6, "287922"),
        (7, "162583"),
        (8, "399871"),
        (9, "520489"),
    ]

    def test_rfc4226_hotp_vectors(self):
        for count, expected in self.RFC_HOTP_VECTORS:
            with self.subTest(counter=count):
                code = hotp(self.RFC_SECRET, count, digits=6)
                self.assertEqual(code, expected)

    def test_generate_secret_valid_base32(self):
        secret = generate_secret(32)
        self.assertEqual(len(secret), 32)
        valid_chars = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ234567")
        self.assertTrue(all(c in valid_chars for c in secret))

    def test_totp_deterministic_with_fixed_time(self):
        # Align to window start (e.g. 1000000010 // 30 is same as 1000000015 // 30)
        t = 1000000000  # 1000000000 % 30 == 10
        code1 = totp(self.RFC_SECRET, time_step=30, t=t)
        code2 = totp(self.RFC_SECRET, time_step=30, t=t + 10)  # t + 10 % 30 == 20 (same window)
        self.assertEqual(code1, code2)
        self.assertEqual(len(code1), 6)

    def test_totp_changes_across_windows(self):
        t1 = 1000000000
        t2 = t1 + 35  # next window
        code1 = totp(self.RFC_SECRET, time_step=30, t=t1)
        code2 = totp(self.RFC_SECRET, time_step=30, t=t2)
        self.assertNotEqual(code1, code2)

    def test_verify_totp_tolerance_window(self):
        t_base = 1700000000
        code_current = totp(self.RFC_SECRET, t=t_base)
        code_past = totp(self.RFC_SECRET, t=t_base - 30)
        code_future = totp(self.RFC_SECRET, t=t_base + 30)
        code_far = totp(self.RFC_SECRET, t=t_base - 90)

        # Within +/- 1 window
        self.assertTrue(verify_totp(code_current, self.RFC_SECRET, t=t_base, window=1))
        self.assertTrue(verify_totp(code_past, self.RFC_SECRET, t=t_base, window=1))
        self.assertTrue(verify_totp(code_future, self.RFC_SECRET, t=t_base, window=1))
        # Outside window
        self.assertFalse(verify_totp(code_far, self.RFC_SECRET, t=t_base, window=1))
        # Wrong code
        self.assertFalse(verify_totp("000000", self.RFC_SECRET, t=t_base, window=1))

    def test_time_remaining(self):
        # 1000 % 30 = 10 -> remaining = 20
        self.assertEqual(time_remaining(30, t=1000), 20)
        # 900 % 30 = 0 -> remaining = 30
        self.assertEqual(time_remaining(30, t=900), 30)

    def test_invalid_secret_raises(self):
        with self.assertRaises(ValueError):
            hotp("INVALID_SECRET_!@#$", 0)

    def test_provisioning_uri(self):
        uri = get_provisioning_uri(self.RFC_SECRET, account_name="alice@example.com", issuer="TestShield")
        self.assertTrue(uri.startswith("otpauth://totp/"))
        self.assertIn("secret=GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", uri)
        self.assertIn("issuer=TestShield", uri)


if __name__ == "__main__":
    unittest.main()
