"""
Tests for port_scanner.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from port_scanner import (
    get_service_name,
    parse_port_spec,
    scan_port,
    COMMON_PORTS,
)


class TestPortScanner(unittest.TestCase):

    def test_get_service_name(self):
        self.assertEqual(get_service_name(80), "HTTP")
        self.assertEqual(get_service_name(443), "HTTPS")
        self.assertEqual(get_service_name(22), "SSH")
        self.assertEqual(get_service_name(3306), "MySQL")

    def test_parse_port_spec_single(self):
        self.assertEqual(parse_port_spec("80"), [80])
        self.assertEqual(parse_port_spec("  443  "), [443])

    def test_parse_port_spec_comma_separated(self):
        ports = parse_port_spec("80, 443, 8080")
        self.assertEqual(ports, [80, 443, 8080])

    def test_parse_port_spec_range(self):
        ports = parse_port_spec("21-25")
        self.assertEqual(ports, [21, 22, 23, 24, 25])

    def test_parse_port_spec_common_preset(self):
        ports = parse_port_spec("common")
        self.assertIn(80, ports)
        self.assertIn(443, ports)
        self.assertEqual(len(ports), len(COMMON_PORTS))

    def test_parse_port_spec_invalid_inputs(self):
        with self.assertRaises(ValueError):
            parse_port_spec("")
        with self.assertRaises(ValueError):
            parse_port_spec("999999")  # > 65535
        with self.assertRaises(ValueError):
            parse_port_spec("0")
        with self.assertRaises(ValueError):
            parse_port_spec("not-a-port")

    def test_scan_port_structure(self):
        # Scan a closed port on loopback (e.g. 64999)
        res = scan_port("127.0.0.1", 64999, timeout=0.3)
        self.assertIsInstance(res, dict)
        self.assertEqual(res["port"], 64999)
        self.assertIn(res["state"], ("open", "closed"))
        self.assertIn("service", res)


if __name__ == "__main__":
    unittest.main()
