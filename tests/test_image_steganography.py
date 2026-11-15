"""
Tests for image_steganography.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from image_steganography import (
    HAS_PILLOW,
    _bytes_to_bits,
    _bits_to_bytes,
)

if HAS_PILLOW:
    from PIL import Image
    from image_steganography import (
        encode_image,
        decode_image,
        get_image_capacity,
    )


class TestImageSteganography(unittest.TestCase):

    def test_bits_bytes_roundtrip(self):
        sample = b"CipherShield Security Toolkit 2026 \x00\xff"
        bits = _bytes_to_bits(sample)
        self.assertEqual(len(bits), len(sample) * 8)
        recovered = _bits_to_bytes(bits)
        self.assertEqual(recovered, sample)

    @unittest.skipUnless(HAS_PILLOW, "Pillow not installed")
    def test_encode_decode_ascii_roundtrip(self):
        # Create a small in-memory 60x60 test image
        img = Image.new("RGB", (60, 60), color=(120, 150, 200))
        secret = "CLASSIFIED_MISSION_OMEGA_007"
        stego_img = encode_image(img, secret)
        decoded = decode_image(stego_img)
        self.assertEqual(decoded, secret)

    @unittest.skipUnless(HAS_PILLOW, "Pillow not installed")
    def test_encode_decode_unicode_and_emojis(self):
        img = Image.new("RGB", (80, 80), color=(50, 80, 110))
        secret = "Top Secret 🛡️ — Key: §99 — café & crème brûlée 🔥"
        stego_img = encode_image(img, secret)
        decoded = decode_image(stego_img)
        self.assertEqual(decoded, secret)

    @unittest.skipUnless(HAS_PILLOW, "Pillow not installed")
    def test_decode_unencoded_image_returns_none(self):
        # A plain uniform image has all 0 LSBs -> length header unpacks to 0 -> returns None
        img = Image.new("RGB", (40, 40), color=(0, 0, 0))
        self.assertIsNone(decode_image(img))

    @unittest.skipUnless(HAS_PILLOW, "Pillow not installed")
    def test_capacity_exceeded_raises_error(self):
        # 10x10 image: 100 pixels * 3 = 300 bits - 32 bits = 268 bits -> 33 bytes max
        img = Image.new("RGB", (10, 10), color="blue")
        huge_msg = "A" * 100  # 100 bytes > 33 bytes
        with self.assertRaises(ValueError):
            encode_image(img, huge_msg)

    @unittest.skipUnless(HAS_PILLOW, "Pillow not installed")
    def test_empty_message_raises_error(self):
        img = Image.new("RGB", (20, 20), color="red")
        with self.assertRaises(ValueError):
            encode_image(img, "")


if __name__ == "__main__":
    unittest.main()
