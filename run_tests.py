"""
CipherShield — Automated Test Suite Runner
Discovers and executes all unit tests across the toolkit.
"""

import unittest
import sys
import time
import os

def run_all_tests():
    start_time = time.time()
    print("=" * 65)
    print("   🛡️  CIPHERSHIELD AUTOMATED TEST SUITE")
    print("=" * 65)
    
    loader = unittest.TestLoader()
    suite = loader.discover("tests", pattern="test_*.py")
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    elapsed = time.time() - start_time
    print("-" * 65)
    print(f"  Tests run       : {result.testsRun}")
    print(f"  Passed          : {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"  Failures        : {len(result.failures)}")
    print(f"  Errors          : {len(result.errors)}")
    print(f"  Execution time  : {elapsed:.2f}s")
    print("=" * 65)
    
    if result.wasSuccessful():
        print("  🎉 ALL TESTS PASSED SUCCESSFULLY! 🛡️\n")
        return 0
    else:
        print("  ❌ SOME TESTS FAILED!\n")
        return 1

if __name__ == "__main__":
    sys.exit(run_all_tests())
