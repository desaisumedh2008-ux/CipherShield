"""
Tests for cipher_tool.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

import cipher_tool
from cipher_tool import (
    caesar_encrypt,
    caesar_decrypt,
    vigenere_encrypt,
    vigenere_decrypt,
    HAS_PYCRYPTODOME
)


class TestCipherTool(unittest.TestCase):

    def test_caesar_encrypt_basic(self):
        self.assertEqual(caesar_encrypt("Hello, World!", 3), "Khoor, Zruog!")

    def test_caesar_decrypt_basic(self):
        self.assertEqual(caesar_decrypt("Khoor, Zruog!", 3), "Hello, World!")

    def test_caesar_roundtrip(self):
        original = "The Quick Brown Fox Jumps Over 13 Lazy Dogs."
        for shift in [1, 3, 13, 25, 29, -5]:
            encrypted = caesar_encrypt(original, shift)
            decrypted = caesar_decrypt(encrypted, shift)
            self.assertEqual(decrypted, original)

    def test_caesar_preserves_case_and_symbols(self):
        self.assertEqual(caesar_encrypt("aBc 123!?", 1), "bCd 123!?")

    def test_vigenere_known_vector(self):
        # Known test vector: ATTACKATDAWN + LEMON = LXFOPVEFRNHR
        plaintext = "ATTACKATDAWN"
        key = "LEMON"
        ciphertext = vigenere_encrypt(plaintext, key)
        self.assertEqual(ciphertext, "LXFOPVEFRNHR")
        self.assertEqual(vigenere_decrypt(ciphertext, key), plaintext)

    def test_vigenere_roundtrip_mixed_case_and_spaces(self):
        original = "Cybersecurity is essential in 2026!"
        key = "Shield"
        encrypted = vigenere_encrypt(original, key)
        decrypted = vigenere_decrypt(encrypted, key)
        self.assertEqual(decrypted, original)

    def test_vigenere_invalid_key_raises(self):
        with self.assertRaises(ValueError):
            vigenere_encrypt("Hello", "12345!@#")
        with self.assertRaises(ValueError):
            vigenere_decrypt("Hello", "")

    def test_pycryptodome_graceful_status(self):
        # Verify module imports and HAS_PYCRYPTODOME is boolean
        self.assertIsInstance(HAS_PYCRYPTODOME, bool)
        if not HAS_PYCRYPTODOME:
            with self.assertRaises(RuntimeError):
                cipher_tool.aes_encrypt("test", "key")
            with self.assertRaises(RuntimeError):
                cipher_tool.des_encrypt("test", "key")
            with self.assertRaises(RuntimeError):
                cipher_tool.rsa_generate_keys()


if __name__ == "__main__":
    unittest.main()
