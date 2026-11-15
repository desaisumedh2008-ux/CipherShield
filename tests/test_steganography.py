"""
Tests for steganography.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from steganography import encode_message, decode_message


class TestSteganography(unittest.TestCase):

    def test_encode_decode_ascii(self):
        cover = "The weather today is surprisingly pleasant in the city."
        secret = "MEET_AT_MIDNIGHT_007"
        stego = encode_message(cover, secret)
        self.assertNotEqual(stego, cover)
        self.assertGreater(len(stego), len(cover))
        decoded = decode_message(stego)
        self.assertEqual(decoded, secret)

    def test_encode_decode_unicode_and_emojis(self):
        cover = "A normal looking status update."
        secret = "Top Secret 🛡️ — Key: §99 — café & crème brûlée 🔥"
        stego = encode_message(cover, secret)
        decoded = decode_message(stego)
        self.assertEqual(decoded, secret)

    def test_single_word_cover(self):
        cover = "Greetings"
        secret = "12345"
        stego = encode_message(cover, secret)
        decoded = decode_message(stego)
        self.assertEqual(decoded, secret)

    def test_no_hidden_message_returns_none(self):
        plain_text = "Just a regular sentence with no hidden zero-width characters."
        self.assertIsNone(decode_message(plain_text))

    def test_empty_inputs_raise_value_error(self):
        with self.assertRaises(ValueError):
            encode_message("", "secret")
        with self.assertRaises(ValueError):
            encode_message("   ", "secret")
        with self.assertRaises(ValueError):
            encode_message("Cover text", "")


if __name__ == "__main__":
    unittest.main()
