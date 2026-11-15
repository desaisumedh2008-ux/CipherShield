# Sumedh's Personal Cybersecurity Project

**Author:** Sumedh Desai  
**Subject:** Python Programming (Semester 2 Minor Project)  
**Topic:** Cybersecurity Toolkit  
**Date:** June 2026 (Last updated: November 2026)  

---

## Overview

This project is a **Cybersecurity Toolkit** containing **9 hands-on security tools** that demonstrate key concepts in information security. All Python scripts run from the command line, and there is also a full web-based interactive dashboard.

---

## Folder Structure

```
CipherShield/
│
├── Python Scripts/              ← Python (.py) CLI tools
│   ├── password_checker.py      — Analyze password strength + entropy
│   ├── password_generator.py    — Generate secure passwords
│   ├── cipher_tool.py           — Caesar, Vigenère, AES, DES & RSA ciphers
│   ├── hash_generator.py        — MD5 / SHA hash generation & cracking
│   ├── network_info.py          — DNS resolve, CIDR, port check
│   ├── steganography.py         — Hide messages in text (UTF-8 aware)
│   ├── encoder_decoder.py       — Base64 & URL encode/decode
│   ├── subnet_calculator.py     — IP subnet calculator
│   └── diff_tool.py             — Text/file difference analyzer
│
├── Web/                         ← Interactive web dashboard
│   ├── index.html               — Main dashboard page
│   ├── CSS/style.css            — Dark glassmorphism stylesheet
│   └── JS/main.js               — Interactive JavaScript logic
│
├── Documentation/               ← Docs (.md, .txt, .html)
│   ├── README.md                — This file
│   ├── audit_report.md          — Comprehensive maintenance & audit report
│   ├── test_results.md          — Browser & functional test results
│   ├── project_report.txt       — Academic project report
│   └── project_technologies.md  — Technology stack details
│
├── Data/                        ← Data files
│   └── common_passwords.txt     — Common password wordlist
│
├── tests/                       ← Automated unit tests (50 tests)
│   ├── __init__.py
│   ├── test_cipher_tool.py
│   ├── test_diff_tool.py
│   ├── test_encoder_decoder.py
│   ├── test_hash_generator.py
│   ├── test_network_info.py
│   ├── test_password_checker.py
│   ├── test_password_generator.py
│   ├── test_steganography.py
│   └── test_subnet_calculator.py
│
├── run_tests.py                 ← Unified test runner
├── LICENSE                      ← MIT License
├── .gitignore
└── README.md                    ← Project overview (root)
```

---

## Tools Included

### 1. 🔐 Password Strength Checker (`password_checker.py`)
- Calculates **Shannon entropy** in bits
- Detects common passwords, repeated chars, and sequential patterns
- Scores password 0–10 with a **strength label** (short passwords capped at 2/10)
- Provides **personalized suggestions** for improvement

### 2. 🔑 Password Generator (`password_generator.py`)
- Cryptographically secure generation via `secrets` module
- Custom length and character set constraints
- Guaranteed output length matches the requested length

### 3. 🔒 Cipher Tool (`cipher_tool.py`)
- **Caesar Cipher** — classic letter-shift encryption
- **Vigenère Cipher** — keyword-based polyalphabetic cipher
- **AES / DES / RSA** — advanced ciphers (optional `pycryptodome` dependency)
- **Brute-force mode** — tries all 25 Caesar shifts

### 4. #️⃣ Hash Generator (`hash_generator.py`)
- Generates **MD5**, **SHA-1**, **SHA-256**, **SHA-512** hashes
- Supports **file hashing** (integrity verification)
- **Constant-time hash comparison** via `hmac.compare_digest`
- **Dictionary-based hash cracking**

### 5. 🌐 Network Info Tool (`network_info.py`)
- **Domain → IP** resolution using Python socket
- **Reverse DNS** lookup (IP → hostname)
- **Local IP** address detection
- **Port connectivity** checker
- **CIDR / Subnet Calculator** using stdlib `ipaddress` module

### 6. 🤫 Text Steganography (`steganography.py`)
- Hides secret messages using **zero-width Unicode characters**
- **UTF-8 aware** — supports emojis, accented characters, and multi-byte text
- Encode and decode messages in any plain text

### 7. 🔄 Encoder/Decoder (`encoder_decoder.py`)
- **Base64** encoding and decoding
- **URL** encoding and decoding

### 8. 🧮 Subnet Calculator (`subnet_calculator.py`)
- Dedicated IP subnet calculation utility

### 9. 📝 Diff Tool (`diff_tool.py`)
- Compare two text blocks or files
- Color-coded additions and deletions

---

## How to Run

### Python Scripts
```bash
# Navigate to the scripts folder
cd "Python Scripts"

# Run any tool directly (Python 3.8+ required)
python password_checker.py
python password_generator.py
python cipher_tool.py
python hash_generator.py
python network_info.py
python steganography.py
python encoder_decoder.py
python subnet_calculator.py
python diff_tool.py
```

> **Requirements:** Python 3.8+. No `pip install` needed — all core tools use the Python standard library only. AES/DES/RSA features require optional `pycryptodome`.

### Run Tests
```bash
python run_tests.py
```

### Web Dashboard
1. Open `Web/index.html` in any modern web browser
2. Click the tab for the tool you want to use
3. All processing is 100% client-side — nothing is sent to any server

---

## Key Concepts Demonstrated

| Concept | Tool |
|---|---|
| Password entropy & information theory | Password Checker |
| Cryptographic random number generation | Password Generator |
| Symmetric encryption (substitution ciphers) | Cipher Tool |
| Cryptographic hash functions & integrity | Hash Generator |
| DNS resolution & IP subnetting | Network Info |
| Steganography (information hiding) | Steganography |
| Data encoding schemes (Base64, URL) | Encoder/Decoder |
| Text comparison algorithms (LCS-based diff) | Diff Tool |

---

## Technologies Used
- **Python 3** — `hashlib`, `hmac`, `secrets`, `socket`, `base64`, `ipaddress`, `difflib` (stdlib only)
- **HTML5** — Semantic structure, ARIA roles
- **CSS3** — Custom properties, glassmorphism, animations
- **JavaScript (ES2020)** — Web Crypto API, DNS-over-HTTPS, TextEncoder/TextDecoder

---

*Built as a minor project for Python Programming — Semester 2.*

---

## ⚖️ License & Disclaimer

### Disclaimer
This toolkit is built purely for **educational and defensive learning purposes**. Always obtain explicit written permission before performing any network tests or analysis on systems you do not own. The author assumes no liability for misuse or damage caused by these tools.

### License
This project is licensed under the **MIT License**. See the [LICENSE](../LICENSE) file in the root directory for full details.

