"""
Tests for password_checker.py
"""

import unittest
import sys
import os
from contextlib import redirect_stdout
from io import StringIO

# Add Python Scripts directory to path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from password_checker import (
    calculate_entropy,
    check_password_strength,
    load_common_passwords,
    print_report,
)


class TestPasswordChecker(unittest.TestCase):

    def test_load_common_passwords(self):
        passwords = load_common_passwords()
        self.assertIsInstance(passwords, set)
        self.assertGreater(len(passwords), 0)
        self.assertIn("password", passwords)
        self.assertIn("123456", passwords)

    def test_calculate_entropy_empty(self):
        self.assertEqual(calculate_entropy(""), 0)

    def test_calculate_entropy_increases_with_pool_and_length(self):
        e_lower = calculate_entropy("abcdef")
        e_mixed = calculate_entropy("Ab1!ef")
        self.assertGreater(e_mixed, e_lower)
        e_longer = calculate_entropy("Ab1!efghijkl")
        self.assertGreater(e_longer, e_mixed)

    def test_common_password_detected(self):
        result = check_password_strength("password123")
        self.assertEqual(result["score"], 0)
        self.assertTrue(any("common password" in s.lower() for s in result["suggestions"]))

    def test_short_password(self):
        result = check_password_strength("Ab1!")
        self.assertLessEqual(result["score"], 4)
        self.assertTrue(any("short" in s.lower() for s in result["suggestions"]))

    def test_repeated_characters_penalty(self):
        r_repeats = check_password_strength("Aaaabbbb1111!!!!")
        self.assertTrue(any("repeating" in s.lower() for s in r_repeats["suggestions"]))

    def test_sequential_patterns_penalty(self):
        r_seq = check_password_strength("MyPassword123!")
        self.assertTrue(any("sequential" in s.lower() for s in r_seq["suggestions"]))

    def test_strong_password(self):
        result = check_password_strength("X9#mK$2vL@8pQ!4zW7&r")
        self.assertGreaterEqual(result["score"], 8)
        self.assertTrue(result["has_lowercase"])
        self.assertTrue(result["has_uppercase"])
        self.assertTrue(result["has_digits"])
        self.assertTrue(result["has_symbols"])
        self.assertIn(result["label"], ["🟢 Strong", "💚 Very Strong"])

    def test_result_structure(self):
        result = check_password_strength("TestPass123!")
        required_keys = [
            "password", "score", "max_score", "label", "entropy_bits",
            "length", "has_lowercase", "has_uppercase", "has_digits",
            "has_symbols", "suggestions"
        ]
        for key in required_keys:
            self.assertIn(key, result)

    def test_report_does_not_print_password(self):
        password = "UniqueTestPassword!123"
        result = check_password_strength(password)
        output = StringIO()
        with redirect_stdout(output):
            print_report(result)
        self.assertNotIn(password, output.getvalue())


if __name__ == "__main__":
    unittest.main()
