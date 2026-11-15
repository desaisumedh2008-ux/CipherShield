"""
Tests for subnet_calculator.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from subnet_calculator import calculate_subnet


class TestSubnetCalculator(unittest.TestCase):

    def test_calculate_subnet_valid(self):
        res = calculate_subnet("192.168.1.100/24")
        self.assertNotIn("error", res)
        self.assertEqual(res["Network Address"], "192.168.1.0")
        self.assertEqual(res["Broadcast Address"], "192.168.1.255")
        self.assertEqual(res["Netmask"], "255.255.255.0")
        self.assertEqual(res["Total Hosts"], 256)
        self.assertEqual(res["Usable Hosts"], 254)

    def test_calculate_subnet_point_to_point(self):
        res = calculate_subnet("10.0.0.1/30")
        self.assertNotIn("error", res)
        self.assertEqual(res["Network Address"], "10.0.0.0")
        self.assertEqual(res["Broadcast Address"], "10.0.0.3")
        self.assertEqual(res["Netmask"], "255.255.255.252")
        self.assertEqual(res["Total Hosts"], 4)
        self.assertEqual(res["Usable Hosts"], 2)

    def test_calculate_subnet_invalid(self):
        res = calculate_subnet("999.999.999.999/24")
        self.assertIn("error", res)

        res2 = calculate_subnet("invalid-ip")
        self.assertIn("error", res2)


if __name__ == "__main__":
    unittest.main()
