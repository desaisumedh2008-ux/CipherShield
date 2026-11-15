"""
Tests for breach_checker.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from breach_checker import (
    sha1_hash,
    split_hash,
    parse_range_response,
    check_password_breach,
)


class TestBreachChecker(unittest.TestCase):

    def test_sha1_hash_known_vector(self):
        # "password" has SHA-1: 5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8
        pwd = "password"
        expected = "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"
        self.assertEqual(sha1_hash(pwd), expected)

    def test_split_hash_valid(self):
        full = "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"
        prefix, suffix = split_hash(full)
        self.assertEqual(prefix, "5BAA6")
        self.assertEqual(suffix, "1E4C9B93F3F0682250B6CF8331B7EE68FD8")
        self.assertEqual(len(prefix), 5)
        self.assertEqual(len(suffix), 35)

    def test_split_hash_invalid_length(self):
        with self.assertRaises(ValueError):
            split_hash("ABC123")

    def test_parse_range_response_match(self):
        sample_api_response = (
            "0018A45C4D1DEF81644B54AB7F969B88D65:1\r\n"
            "1E4C9B93F3F0682250B6CF8331B7EE68FD8:3861493\r\n"
            "00D4F6E8DA6EEC1079BDD77B228F111626A:12\r\n"
        )
        target = "1E4C9B93F3F0682250B6CF8331B7EE68FD8"
        count = parse_range_response(sample_api_response, target)
        self.assertEqual(count, 3861493)

    def test_parse_range_response_no_match(self):
        sample_api_response = (
            "0018A45C4D1DEF81644B54AB7F969B88D65:1\r\n"
            "00D4F6E8DA6EEC1079BDD77B228F111626A:12\r\n"
        )
        target = "FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF"
        count = parse_range_response(sample_api_response, target)
        self.assertEqual(count, 0)

    def test_empty_password_handling(self):
        res = check_password_breach("")
        self.assertFalse(res["pwned"])
        self.assertEqual(res["count"], 0)
        self.assertIsNotNone(res["error"])


if __name__ == "__main__":
    unittest.main()
