"""
Tests for password_generator.py
"""

import unittest
import string
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from password_generator import generate_password


class TestPasswordGenerator(unittest.TestCase):

    def test_default_generation(self):
        pwd = generate_password()
        self.assertEqual(len(pwd), 16)
        self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
        self.assertTrue(any(c in string.ascii_lowercase for c in pwd))
        self.assertTrue(any(c in string.digits for c in pwd))
        self.assertTrue(any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in pwd))

    def test_custom_lengths(self):
        for l in [1, 2, 5, 12, 32, 64]:
            pwd = generate_password(length=l)
            self.assertEqual(len(pwd), l, f"Failed for requested length {l}")

    def test_only_digits(self):
        pwd = generate_password(length=10, use_upper=False, use_lower=False, use_digits=True, use_symbols=False)
        self.assertEqual(len(pwd), 10)
        self.assertTrue(all(c in string.digits for c in pwd))

    def test_only_uppercase(self):
        pwd = generate_password(length=10, use_upper=True, use_lower=False, use_digits=False, use_symbols=False)
        self.assertEqual(len(pwd), 10)
        self.assertTrue(all(c in string.ascii_uppercase for c in pwd))

    def test_no_charset_selected_raises_error(self):
        with self.assertRaises(ValueError):
            generate_password(use_upper=False, use_lower=False, use_digits=False, use_symbols=False)

    def test_invalid_length_raises_error(self):
        with self.assertRaises(ValueError):
            generate_password(length=0)
        with self.assertRaises(ValueError):
            generate_password(length=-5)


if __name__ == "__main__":
    unittest.main()
