"""
Tests for blockchain_demo.py
"""

import unittest
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "Python Scripts"))

from blockchain_demo import Block, Blockchain


class TestBlockchainDemo(unittest.TestCase):

    def test_block_hash_deterministic(self):
        b = Block(index=1, timestamp=1700000000.0, data="Test Data", previous_hash="0000", nonce=42)
        h1 = b.calculate_hash()
        h2 = b.calculate_hash()
        self.assertEqual(h1, h2)
        self.assertEqual(len(h1), 64)

    def test_block_hash_changes_with_data_or_nonce(self):
        b1 = Block(index=1, timestamp=1700000000.0, data="Secret 1", previous_hash="0000", nonce=1)
        b2 = Block(index=1, timestamp=1700000000.0, data="Secret 2", previous_hash="0000", nonce=1)
        b3 = Block(index=1, timestamp=1700000000.0, data="Secret 1", previous_hash="0000", nonce=2)
        self.assertNotEqual(b1.calculate_hash(), b2.calculate_hash())
        self.assertNotEqual(b1.calculate_hash(), b3.calculate_hash())

    def test_block_mining_difficulty(self):
        b = Block(index=1, timestamp=1700000000.0, data="PoW Test", previous_hash="0000")
        mined_hash = b.mine(difficulty=2)
        self.assertTrue(mined_hash.startswith("00"))
        self.assertEqual(b.hash, mined_hash)

    def test_blockchain_genesis(self):
        bc = Blockchain(difficulty=2)
        self.assertEqual(len(bc.chain), 1)
        genesis = bc.chain[0]
        self.assertEqual(genesis.index, 0)
        self.assertTrue(genesis.hash.startswith("00"))

    def test_blockchain_add_block_and_chaining(self):
        bc = Blockchain(difficulty=2)
        b1 = bc.add_block("Transfer $50 to Alice")
        self.assertEqual(len(bc.chain), 2)
        self.assertEqual(b1.index, 1)
        self.assertEqual(b1.previous_hash, bc.chain[0].hash)
        self.assertTrue(b1.hash.startswith("00"))

    def test_blockchain_validation_success(self):
        bc = Blockchain(difficulty=2)
        bc.add_block("Payload 1")
        bc.add_block("Payload 2")
        valid, msg, bad_idx = bc.is_chain_valid()
        self.assertTrue(valid)
        self.assertIsNone(bad_idx)

    def test_blockchain_tamper_detection(self):
        bc = Blockchain(difficulty=2)
        bc.add_block("Original Data 1")
        bc.add_block("Original Data 2")

        # Tamper with block 1
        tampered = bc.tamper_block(1, "Hacked / Fraudulent Data")
        self.assertTrue(tampered)

        valid, msg, bad_idx = bc.is_chain_valid()
        self.assertFalse(valid)
        self.assertEqual(bad_idx, 1)


if __name__ == "__main__":
    unittest.main()
