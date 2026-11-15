"""
Tests for network_info.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from network_info import cidr_info, check_port


class TestNetworkInfo(unittest.TestCase):

    def test_cidr_info_slash_24(self):
        info = cidr_info("192.168.1.0/24")
        self.assertEqual(info["network"], "192.168.1.0")
        self.assertEqual(info["broadcast"], "192.168.1.255")
        self.assertEqual(info["subnet_mask"], "255.255.255.0")
        self.assertEqual(info["first_host"], "192.168.1.1")
        self.assertEqual(info["last_host"], "192.168.1.254")
        self.assertEqual(info["total_hosts"], 254)
        self.assertEqual(info["prefix"], 24)

    def test_cidr_info_slash_16(self):
        info = cidr_info("10.0.0.0/16")
        self.assertEqual(info["network"], "10.0.0.0")
        self.assertEqual(info["broadcast"], "10.0.255.255")
        self.assertEqual(info["subnet_mask"], "255.255.0.0")
        self.assertEqual(info["total_hosts"], 65534)
        self.assertEqual(info["prefix"], 16)

    def test_cidr_info_slash_32(self):
        info = cidr_info("192.168.1.50/32")
        self.assertEqual(info["network"], "192.168.1.50")
        self.assertEqual(info["broadcast"], "192.168.1.50")
        self.assertEqual(info["total_hosts"], 0)

    def test_cidr_info_invalid_raises(self):
        invalid_inputs = [
            "999.999.999.999/24",
            "192.168.1.0/35",
            "not_a_cidr",
            "192.168.1.0/-1",
            "192.168.1.1"
        ]
        for item in invalid_inputs:
            with self.assertRaises(ValueError, msg=f"Should raise ValueError for: {item}"):
                cidr_info(item)

    def test_check_port_returns_bool(self):
        # 127.0.0.1 on an unlikely high port should return False
        status = check_port("127.0.0.1", 59999, timeout=0.5)
        self.assertIsInstance(status, bool)


if __name__ == "__main__":
    unittest.main()
