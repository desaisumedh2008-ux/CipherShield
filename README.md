# 🛡️ CipherShield — Cybersecurity Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-00d4ff.svg)](LICENSE)
[![Made with Python](https://img.shields.io/badge/Python-3.8+-00ff88.svg)](https://python.org)
[![100% Client-Side](https://img.shields.io/badge/Web-100%25%20Client--Side-a855f7.svg)](#web-dashboard)

**A powerful, open-source cybersecurity toolkit featuring 12+ security tools — all in one sleek web dashboard with companion Python CLI scripts.**

> Built for learning, exploration, and real-world security analysis. Zero backend. 100% privacy.

🔗 **Live Demo:** [https://desaisumedh2008-ux.github.io/CipherShield/Web/](https://desaisumedh2008-ux.github.io/CipherShield/Web/)

---

## ✨ Features

| # | Tool | Description |
|---|------|-------------|
| 🔐 | **Password Analyzer** | Real-time entropy calculation, pattern detection & strength scoring |
| 🔑 | **Password Generator** | Cryptographically secure password generation with custom constraints |
| 🔍 | **Breach Checker (HIBP)** | Check if password has been compromised via privacy-safe k-anonymity API |
| 🔒 | **Cipher Tool** | Browser AES-GCM plus classical cipher demos; Python CLI AES-GCM and RSA (DES removed) |
| #️⃣ | **Hash Generator & Cracker** | Generate MD5, SHA-1, SHA-256, SHA-512 hashes & dictionary-attack cracker |
| 🌐 | **Network Info** | DNS lookup (Google DoH), reverse DNS, and CIDR subnet calculator |
| 🔎 | **Port Scanner** | Multithreaded TCP port scanner to probe active network services |
| 🤫 | **Text Steganography** | Hide secret messages in plain text using zero-width Unicode |
| 🖼️ | **Image Steganography** | Hide arbitrary text into image pixels (PNG) using LSB manipulation |
| 🔑 | **2FA / OTP Authenticator** | RFC 6238 TOTP/HOTP generator compatible with Google Authenticator |
| ⛓️ | **Blockchain & Proof-of-Work** | Interactive ledger with SHA-256 block linking, mining & tamper detection |
| 🔄 | **Encoder/Decoder** | Base64 and URL encoding/decoding |
| 📝 | **Diff Tool** | Compare two text blocks with color-coded additions & deletions |

---

## 🖥️ Screenshots

> *Open `Web/index.html` in your browser to see the full dark glassmorphism dashboard.*

---

## 📁 Project Structure

```
CipherShield/
│
├── Python Scripts/              ← Standalone Python CLI tools
│   ├── password_checker.py      — Analyze password strength + entropy
│   ├── password_generator.py    — Generate secure passwords
│   ├── breach_checker.py        — Check password breaches via HIBP k-anonymity
│   ├── cipher_tool.py           — Caesar, Vigenère, AES-GCM & RSA (optional pycryptodome)
│   ├── hash_generator.py        — MD5 / SHA hashing + cracking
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
│   ├── CSS/style.css            — Dark glassmorphism theme
│   └── JS/main.js               — Interactive JavaScript logic (100% client-side)
│
├── Documentation/               ← Project docs & reports
│   ├── README.md                — Detailed project documentation
│   ├── audit_report.md          — Maintenance & audit report
│   ├── test_results.md          — Browser test results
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
└── README.md                    ← This file
```

---

## 🚀 Quick Start

### Web Dashboard (Recommended)
```bash
# Simply open in your browser — no server needed!
open Web/index.html
```
All processing is **100% client-side** — your data never leaves your browser.

### Python CLI Tools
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

### Run Automated Tests
```bash
python run_tests.py
```

---

## 🔑 Key Concepts Demonstrated

| Concept | Tool |
|---------|------|
| Password entropy & information theory | Password Analyzer |
| Cryptographic random number generation | Password Generator |
| k-Anonymity & privacy-preserving lookups | Breach Checker (HIBP) |
| Symmetric & asymmetric encryption | Cipher Tool |
| Cryptographic hash functions & integrity | Hash Generator |
| Network scanning & transport layer probing | Port Scanner |
| DNS resolution & IP subnetting | Network Info |
| Text steganography (Unicode zero-width) | Text Steganography |
| Spatial domain image steganography (LSB) | Image Steganography |
| Two-factor authentication (HMAC/Time-based) | 2FA / OTP Authenticator |
| Distributed consensus & proof-of-work mining | Blockchain Demo |
| Data encoding schemes (Base64, URL) | Encoder/Decoder |
| Text comparison algorithms (LCS-based diff) | Diff Tool |

---

## 🛠️ Technologies

- **Python 3** — `hashlib`, `secrets`, `socket`, `base64`, `ipaddress`, `difflib` (stdlib only)
- **HTML5** — Semantic structure, ARIA accessibility roles
- **CSS3** — Custom properties, glassmorphism, smooth animations
- **JavaScript (ES2020)** — Web Crypto API, DNS-over-HTTPS, LCS diff algorithm

---

## ⚖️ License & Disclaimer

### Disclaimer
This toolkit is built purely for **educational and defensive learning purposes**. Always obtain explicit written permission before performing any network tests or analysis on systems you do not own. The author assumes no liability for misuse.

### License
This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

**Author:** Sumedh Desai  
**Year:** 2026

