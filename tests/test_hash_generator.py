"""
Tests for hash_generator.py
"""

import unittest
import tempfile
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from hash_generator import (
    hash_text,
    hash_file,
    compare_hashes,
    detect_hash_type,
    crack_hash
)


class TestHashGenerator(unittest.TestCase):

    def test_hash_text_known_vectors(self):
        # Empty string vectors
        res_empty = hash_text("", "all")
        self.assertEqual(res_empty["md5"], "d41d8cd98f00b204e9800998ecf8427e")
        self.assertEqual(res_empty["sha1"], "da39a3ee5e6b4b0d3255bfef95601890afd80709")
        self.assertEqual(res_empty["sha256"], "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")

        # Specific algorithm
        res_sha256 = hash_text("hello", "sha256")
        self.assertEqual(res_sha256["sha256"], "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824")

    def test_hash_text_invalid_algo(self):
        with self.assertRaises(ValueError):
            hash_text("test", "sha999")

    def test_hash_file(self):
        with tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8") as tf:
            tf.write("CipherShield file integrity test")
            temp_path = tf.name

        try:
            expected = hash_text("CipherShield file integrity test", "sha256")["sha256"]
            actual = hash_file(temp_path, "sha256")
            self.assertEqual(actual, expected)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_compare_hashes(self):
        h1 = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        h2 = "2CF24DBA5FB0A30E26E83B2AC5B9E29E1B161E5C1FA7425E73043362938B9824"
        h3 = "0000000000000000000000000000000000000000000000000000000000000000"
        self.assertTrue(compare_hashes(h1, h2))
        self.assertFalse(compare_hashes(h1, h3))

    def test_detect_hash_type(self):
        self.assertEqual(detect_hash_type("d41d8cd98f00b204e9800998ecf8427e"), "md5")
        self.assertEqual(detect_hash_type("da39a3ee5e6b4b0d3255bfef95601890afd80709"), "sha1")
        self.assertEqual(detect_hash_type("e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"), "sha256")
        self.assertIsNone(detect_hash_type("invalid_length_hash"))

    def test_crack_hash_known_password(self):
        # MD5 for "password" = 5f4dcc3b5aa765d61d8327deb882cf99
        pwd_hash = "5f4dcc3b5aa765d61d8327deb882cf99"
        result, algo, err = crack_hash(pwd_hash)
        self.assertEqual(result, "password")
        self.assertEqual(algo, "md5")
        self.assertIsNone(err)


if __name__ == "__main__":
    unittest.main()
