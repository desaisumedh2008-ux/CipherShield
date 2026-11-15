"""
========================================
  BLOCKCHAIN & PROOF-OF-WORK DEMO
  Sumedh's Personal Cybersecurity Project
========================================
Demonstrates fundamental cryptographic ledger concepts:
  - Cryptographic linking (SHA-256 block chaining)
  - Proof-of-Work (PoW) consensus mining
  - Immutability & tamper-evident verification
  - Avalanche effect upon ledger tampering
"""

import hashlib
import json
import time


class Block:
    """Represents a single block in the cryptographic chain."""

    def __init__(self, index, timestamp, data, previous_hash="", nonce=0, block_hash=""):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = block_hash or self.calculate_hash()

    def calculate_hash(self):
        """Compute SHA-256 hash of block contents including nonce."""
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
        }
        encoded = json.dumps(payload, sort_keys=True).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def mine(self, difficulty=2):
        """
        Proof-of-Work: iterate nonce until hash starts with `difficulty` zeros.
        """
        target_prefix = "0" * difficulty
        while not self.hash.startswith(target_prefix):
            self.nonce += 1
            self.hash = self.calculate_hash()
        return self.hash

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash,
        }


class Blockchain:
    """Manages an immutable chain of cryptographically linked blocks."""

    def __init__(self, difficulty=2):
        self.difficulty = difficulty
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        """Create the first block in the blockchain (Genesis)."""
        genesis = Block(
            index=0,
            timestamp=1700000000.0,
            data="Genesis Block — CipherShield Secure Ledger Initialized",
            previous_hash="0" * 64,
            nonce=0,
        )
        genesis.mine(self.difficulty)
        return genesis

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        """Create, mine, and append a new block to the chain."""
        latest = self.get_latest_block()
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=data,
            previous_hash=latest.hash,
            nonce=0,
        )
        new_block.mine(self.difficulty)
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self):
        """
        Verify the integrity of the blockchain:
          1. Check hash recalculation matches stored hash
          2. Check previous_hash matches actual previous block's hash
          3. Check proof-of-work satisfies difficulty
        
        :return: (is_valid: bool, message: str, invalid_index: int or None)
        """
        for i in range(len(self.chain)):
            current = self.chain[i]

            # 1. Verify block data has not been modified
            if current.hash != current.calculate_hash():
                return False, f"Block #{i} hash mismatch (data was tampered with)", i

            # 2. Verify PoW target
            if not current.hash.startswith("0" * self.difficulty):
                return False, f"Block #{i} does not satisfy PoW difficulty ({self.difficulty} zeros)", i

            # 3. Verify cryptographic link with previous block
            if i > 0:
                prev = self.chain[i - 1]
                if current.previous_hash != prev.hash:
                    return False, f"Block #{i} previous_hash does not match Block #{i - 1} hash", i

        return True, "Blockchain integrity verified. All blocks valid.", None

    def tamper_block(self, index, new_data):
        """
        Maliciously alter a block's payload to demonstrate tamper detection.
        """
        if 0 <= index < len(self.chain):
            self.chain[index].data = new_data
            # Deliberately do NOT update hash to show detection of direct tampering
            return True
        return False

    def to_dict(self):
        return [b.to_dict() for b in self.chain]


def display_menu():
    print("\n" + "=" * 55)
    print("    ⛓️  CIPHERSHIELD BLOCKCHAIN & PROOF-OF-WORK")
    print("=" * 55)
    print("  [1] View Blockchain Ledger")
    print("  [2] Mine a New Block (Add Security Event/Transaction)")
    print("  [3] Validate Blockchain Integrity")
    print("  [4] Simulate Tamper Attack on a Block")
    print("  [5] Change Mining Difficulty")
    print("  [0] Exit")
    print("=" * 55)


if __name__ == "__main__":
    bc = Blockchain(difficulty=2)
    # Seed with a couple sample blocks
    bc.add_block("Audit Log: System firewall rule updated (#FW-802)")
    bc.add_block("Access Granted: Admin authenticated via 2FA token")

    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Ledger preserved. 🛡️\n")
            break

        elif choice == "1":
            print(f"\n  ⛓️ Current Blockchain (Difficulty: {bc.difficulty} zeros, Length: {len(bc.chain)}):")
            for b in bc.chain:
                print("  " + "─" * 50)
                print(f"  Block #{b.index}")
                print(f"  Data     : {b.data}")
                print(f"  Hash     : {b.hash}")
                print(f"  PrevHash : {b.previous_hash}")
                print(f"  Nonce    : {b.nonce}")
            print("  " + "─" * 50)

        elif choice == "2":
            data = input("\n  Enter data/event for new block: ").strip()
            if not data:
                print("  ❌ Data cannot be empty.")
                continue
            print(f"  ⛏️ Mining block (finding hash with {bc.difficulty} leading zeros)...")
            start_t = time.time()
            new_b = bc.add_block(data)
            dur = time.time() - start_t
            print(f"  🎉 Block #{new_b.index} successfully mined!")
            print(f"  Nonce: {new_b.nonce:,} | Time: {dur:.3f}s")
            print(f"  Hash : {new_b.hash}")

        elif choice == "3":
            valid, msg, bad_idx = bc.is_chain_valid()
            if valid:
                print(f"\n  ✅ {msg}")
            else:
                print(f"\n  🚨 TAMPER DETECTED: {msg}")
                print(f"  Corruption identified at Block #{bad_idx}!")

        elif choice == "4":
            idx_str = input(f"  Enter block index to tamper (0–{len(bc.chain)-1}): ").strip()
            try:
                idx = int(idx_str)
                fake = input("  Enter fraudulent data: ").strip()
                if bc.tamper_block(idx, fake):
                    print(f"\n  ⚠️ Block #{idx} data replaced with fraudulent payload.")
                    print("  Run option [3] to see how cryptographic chaining catches it!")
                else:
                    print("  ❌ Invalid block index.")
            except ValueError:
                print("  ❌ Please enter a valid number.")

        elif choice == "5":
            diff_str = input(f"  Enter new difficulty (1–5 zeros, current: {bc.difficulty}): ").strip()
            try:
                d = int(diff_str)
                if 1 <= d <= 5:
                    bc.difficulty = d
                    print(f"  ✅ Difficulty set to {d} leading zeros.")
                else:
                    print("  ❌ Choose between 1 and 5.")
            except ValueError:
                print("  ❌ Invalid input.")

        else:
            print("  ❌ Invalid option. Please choose 0–5.")
