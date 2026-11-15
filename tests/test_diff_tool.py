"""
Tests for diff_tool.py
"""

import unittest
import tempfile
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from diff_tool import compare_text, compare_files


class TestDiffTool(unittest.TestCase):

    def test_compare_text_identical(self):
        text = "Line 1\nLine 2\nLine 3"
        diff = compare_text(text, text)
        self.assertEqual(diff, [])

    def test_compare_text_differences(self):
        text1 = "apple\nbanana\ncherry"
        text2 = "apple\nblueberry\ncherry\ndate"
        diff = compare_text(text1, text2)
        self.assertGreater(len(diff), 0)
        diff_str = "".join(diff)
        self.assertIn("-banana", diff_str)
        self.assertIn("+blueberry", diff_str)
        self.assertIn("+date", diff_str)

    def test_compare_files(self):
        with tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8") as f1, \
             tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8") as f2:
            f1.write("alpha\nbeta\ngamma")
            f2.write("alpha\nbeta\ndelta")
            p1 = f1.name
            p2 = f2.name

        try:
            diff = compare_files(p1, p2)
            self.assertIsInstance(diff, list)
            diff_str = "".join(diff)
            self.assertIn("-gamma", diff_str)
            self.assertIn("+delta", diff_str)
        finally:
            if os.path.exists(p1): os.remove(p1)
            if os.path.exists(p2): os.remove(p2)

    def test_compare_files_not_found(self):
        result = compare_files("nonexistent_file_a.txt", "nonexistent_file_b.txt")
        self.assertIn("Error", result)


if __name__ == "__main__":
    unittest.main()
