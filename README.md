# 🛡️ CipherShield — Cybersecurity Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-00d4ff.svg)](LICENSE)
[![Made with Python](https://img.shields.io/badge/Python-3.8+-00ff88.svg)](https://python.org)
[![100% Client-Side](https://img.shields.io/badge/Web-100%25%20Client--Side-a855f7.svg)](#web-dashboard)

**A powerful, open-source cybersecurity toolkit featuring 7+ security tools — all in one sleek web dashboard with companion Python CLI scripts.**

> Built for learning, exploration, and real-world security analysis. Zero backend. Zero dependencies. 100% privacy.

🔗 **Live Demo:** [https://yourusername.github.io/CipherShield/Web/](https://yourusername.github.io/CipherShield/Web/)

---

## ✨ Features

| # | Tool | Description |
|---|------|-------------|
| 🔐 | **Password Analyzer** | Real-time entropy calculation, pattern detection & strength scoring |
| 🔑 | **Password Generator** | Cryptographically secure password generation with custom constraints |
| 🔒 | **Cipher Tool** | Caesar & Vigenère cipher — encrypt, decrypt, or brute-force |
| #️⃣ | **Hash Generator** | Generate MD5, SHA-1, SHA-256 & SHA-512 hashes instantly |
| 🌐 | **Network Info** | DNS lookup (via Google DoH) and CIDR subnet calculator |
| 🤫 | **Steganography** | Hide secret messages in plain text using zero-width Unicode |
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
│   ├── cipher_tool.py           — Caesar, Vigenère, AES, DES & RSA
│   ├── hash_generator.py        — MD5 / SHA hashing + cracking
│   ├── network_info.py          — DNS resolve, CIDR, port check
│   ├── steganography.py         — Hide messages in text (UTF-8 aware)
│   ├── encoder_decoder.py       — Base64 & URL encode/decode
│   ├── subnet_calculator.py     — IP subnet calculator
│   └── diff_tool.py             — Text/file difference analyzer
│
├── Web/                         ← Interactive web dashboard
│   ├── index.html               — Main dashboard page
│   ├── CSS/style.css            — Dark glassmorphism theme
│   └── JS/main.js               — Interactive JavaScript logic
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
├── tests/                       ← Automated unit tests (50 tests)
│   └── test_*.py                — Per-tool test modules
│
├── run_tests.py                 ← Unified test runner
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
python cipher_tool.py
python hash_generator.py
python network_info.py
python steganography.py
python encoder_decoder.py
python subnet_calculator.py
python diff_tool.py
```

> **Requirements:** Python 3.8+. No `pip install` needed — all tools use the Python standard library only.

---

## 🔑 Key Concepts Demonstrated

| Concept | Tool |
|---------|------|
| Password entropy & information theory | Password Analyzer |
| Cryptographic random number generation | Password Generator |
| Symmetric encryption (substitution ciphers) | Cipher Tool |
| Cryptographic hash functions & integrity | Hash Generator |
| DNS resolution & IP subnetting | Network Info |
| Steganography (information hiding) | Steganography |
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

