"""
Tests for encoder_decoder.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from encoder_decoder import base64_encode, base64_decode, url_encode, url_decode


class TestEncoderDecoder(unittest.TestCase):

    def test_base64_known_vector(self):
        text = "Hello World"
        encoded = base64_encode(text)
        self.assertEqual(encoded, "SGVsbG8gV29ybGQ=")
        decoded = base64_decode(encoded)
        self.assertEqual(decoded, text)

    def test_base64_unicode_and_symbols(self):
        text = "CipherShield 🛡️ — Security 2026!"
        encoded = base64_encode(text)
        decoded = base64_decode(encoded)
        self.assertEqual(decoded, text)

    def test_url_encode_decode(self):
        text = "name=Sumedh Desai&tool=CipherShield&lang=Python 3.11"
        encoded = url_encode(text)
        self.assertIn("%20", encoded)
        decoded = url_decode(encoded)
        self.assertEqual(decoded, text)

    def test_base64_invalid_decode(self):
        invalid_b64 = "This is definitely not base64 !!!"
        result = base64_decode(invalid_b64)
        # Should return an error message or indicator
        self.assertTrue(isinstance(result, str))


if __name__ == "__main__":
    unittest.main()
