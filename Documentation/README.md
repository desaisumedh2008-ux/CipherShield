# Sumedh's Personal Cybersecurity Project

**Author:** Sumedh Desai  
**Subject:** Python Programming (Semester 2 Minor Project)  
**Topic:** Cybersecurity Toolkit  
**Date:** June 2026 (Last updated: November 2026)  

---

## Overview

This project is a **Cybersecurity Toolkit** containing **14 hands-on security tools** that demonstrate key concepts in information security. All Python scripts run from the command line, and there is also a full web-based interactive dashboard (100% client-side, zero backend dependencies).

---

## Folder Structure

```
CipherShield/
│
├── Python Scripts/              ← Python (.py) CLI tools
│   ├── password_checker.py      — Analyze password strength + entropy
│   ├── password_generator.py    — Generate secure passwords
│   ├── breach_checker.py        — Check password breaches via HIBP k-anonymity
│   ├── cipher_tool.py           — Caesar, Vigenère, AES-GCM & RSA ciphers (optional pycryptodome)
│   ├── hash_generator.py        — MD5 / SHA hash generation & cracking
│   ├── network_info.py          — DNS resolve, CIDR, port check
│   ├── port_scanner.py          — Multithreaded TCP port scanner
│   ├── steganography.py         — Hide messages in text (UTF-8 aware)
│   ├── image_steganography.py   — LSB image steganography (Pillow)
│   ├── otp_generator.py         — RFC 6238 TOTP / RFC 4226 HOTP generator
│   ├── blockchain_demo.py       — SHA-256 Blockchain with Proof-of-Work
│   ├── encoder_decoder.py       — Base64 & URL encode/decode
│   ├── subnet_calculator.py     — IP subnet calculator
│   └── diff_tool.py             — Text/file difference analyzer
│
├── Web/                         ← Interactive web dashboard
│   ├── index.html               — Main dashboard page (12 tool tabs)
│   ├── CSS/style.css            — Dark glassmorphism stylesheet
│   └── JS/main.js               — Interactive JavaScript logic (100% client-side)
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
├── tests/                       ← Automated unit tests (84 tests, 100% pass)
│   ├── test_blockchain_demo.py
│   ├── test_breach_checker.py
│   ├── test_cipher_tool.py
│   ├── test_diff_tool.py
│   ├── test_encoder_decoder.py
│   ├── test_hash_generator.py
│   ├── test_image_steganography.py
│   ├── test_network_info.py
│   ├── test_otp_generator.py
│   ├── test_password_checker.py
│   ├── test_password_generator.py
│   ├── test_port_scanner.py
│   ├── test_steganography.py
│   └── test_subnet_calculator.py
│
├── run_tests.py                 ← Unified test runner
├── requirements.txt             ← Optional dependencies (pycryptodome, Pillow)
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

### 3. 🔍 Password Breach Checker (`breach_checker.py`)
- Privacy-preserving check via Troy Hunt's **Have I Been Pwned** API
- Uses the **k-Anonymity model** — transmits only the first 5 chars of the SHA-1 hash
- Never exposes the password over the network

### 4. 🔒 Cipher Tool (`cipher_tool.py`)
- **Caesar Cipher** — classic letter-shift encryption
- **Vigenère Cipher** — keyword-based polyalphabetic cipher
- **AES-GCM / RSA** — authenticated and public-key encryption (optional `pycryptodome` dependency for the Python CLI); DES has been removed
- **Brute-force mode** — tries all 25 Caesar shifts

### 5. #️⃣ Hash Generator (`hash_generator.py`)
- Generates **MD5**, **SHA-1**, **SHA-256**, **SHA-512** hashes
- Supports **file hashing** (integrity verification)
- **Constant-time hash comparison** via `hmac.compare_digest`
- **Dictionary-based hash cracking**

### 6. 🌐 Network Info Tool (`network_info.py`)
- **Domain → IP** resolution using Python socket
- **Reverse DNS** lookup (IP → hostname)
- **Local IP** address detection
- **Port connectivity** checker
- **CIDR / Subnet Calculator** using stdlib `ipaddress` module

### 7. 🔎 TCP Port Scanner (`port_scanner.py`)
- Multithreaded TCP port scanner powered by `concurrent.futures`
- Identifies active services across well-known ports (FTP, SSH, HTTP, HTTPS, MySQL, etc.)
- Supports flexible port specifications (`80,443`, `20-25`, or `common`)

### 8. 🤫 Text Steganography (`steganography.py`)
- Hides secret messages using **zero-width Unicode characters**
- **UTF-8 aware** — supports emojis, accented characters, and multi-byte text
- Invisible to human eyes and standard text viewers

### 9. 🖼️ Image Steganography (`image_steganography.py`)
- Spatial-domain **Least Significant Bit (LSB)** encoding
- Embeds 32-bit length header and secret message into RGB pixel channels
- Output indistinguishable from original cover image

### 10. 🔑 2FA / OTP Authenticator (`otp_generator.py`)
- **TOTP (RFC 6238)** time-based 6-digit codes refreshing every 30 seconds
- **HOTP (RFC 4226)** counter-based codes
- Compatible with Google Authenticator, Authy, and Microsoft Authenticator
- Generates standard `otpauth://` provisioning URIs

### 11. ⛓️ Blockchain & Proof-of-Work Demo (`blockchain_demo.py`)
- Demonstrates SHA-256 block chaining, proof-of-work consensus mining, and tamper detection
- Configurable mining difficulty (leading zero bits)
- Instant avalanche detection when a previous block is altered

### 12. 🔄 Encoder/Decoder (`encoder_decoder.py`)
- **Base64** encoding and decoding
- **URL** encoding and decoding

### 13. 🧮 Subnet Calculator (`subnet_calculator.py`)
- Dedicated IP subnet calculation utility

### 14. 📝 Diff Tool (`diff_tool.py`)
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
python breach_checker.py
python cipher_tool.py
python hash_generator.py
python network_info.py
python port_scanner.py
python steganography.py
python image_steganography.py
python otp_generator.py
python blockchain_demo.py
python encoder_decoder.py
python subnet_calculator.py
python diff_tool.py
```

> **Requirements:** Python 3.8+. Core tools use Python standard library only. Optional libraries: `pycryptodome` (for AES-GCM/RSA in the Python CLI) and `Pillow` (for Image Steganography). The browser AES-GCM tool uses the Web Crypto API.

### Run Tests
```bash
python run_tests.py
```

### Web Dashboard
1. Open `Web/index.html` in any modern web browser
2. Click any of the 10 tool tabs
3. All processing is 100% client-side — zero server backend required

---

## Key Concepts Demonstrated

| Concept | Tool |
|---|---|
| Password entropy & information theory | Password Checker |
| Cryptographic random number generation | Password Generator |
| k-Anonymity & privacy-preserving lookups | Breach Checker (HIBP) |
| Symmetric & asymmetric encryption | Cipher Tool |
| Cryptographic hash functions & integrity | Hash Generator |
| Network transport layer & port scanning | Port Scanner |
| DNS resolution & IP subnetting | Network Info |
| Text steganography (Unicode zero-width) | Text Steganography |
| Spatial-domain pixel steganography (LSB) | Image Steganography |
| Time-based one-time passwords (TOTP/HOTP) | 2FA / OTP Authenticator |
| Distributed ledgers & proof-of-work mining | Blockchain Demo |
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

