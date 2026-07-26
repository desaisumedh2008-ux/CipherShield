# Sumedh's Personal Cybersecurity Project

**Author:** Sumedh Desai  
**Subject:** Python Programming (Semester 2 Minor Project)  
**Topic:** Cybersecurity Toolkit  
**Date:** June 2026  

---

## Overview

This project is a **Cybersecurity Toolkit** containing five hands-on security tools that demonstrate key concepts in information security. All Python scripts run from the command line, and there is also a full web-based interactive dashboard.

---

## Folder Structure

```
Sumedh's Personal Project/
│
├── Python Scripts/          ← Python (.py) tool scripts
│   ├── password_checker.py  — Analyze password strength + entropy
│   ├── cipher_tool.py       — Caesar & Vigenère cipher
│   ├── hash_generator.py    — MD5 / SHA hash generation
│   ├── network_info.py      — DNS resolve, CIDR, port check
│   └── steganography.py     — Hide messages in text
│
├── Web/                     ← Web dashboard (open in browser)
│   ├── index.html           — Main dashboard page
│   ├── CSS/style.css        — Dark glassmorphism stylesheet
│   └── JS/main.js           — Interactive JavaScript logic
│
├── Documentation/           ← Docs (.md, .txt)
│   ├── README.md            — This file
│   └── project_report.txt   — Detailed project report
│
└── Data/                    ← Data files (.txt)
    └── common_passwords.txt — Common password wordlist
```

---

## Tools Included

### 1. 🔐 Password Strength Checker (`password_checker.py`)
- Calculates **Shannon entropy** in bits
- Detects common passwords, repeated chars, and sequential patterns
- Scores password 0–10 with a **strength label**
- Provides **personalized suggestions** for improvement

### 2. 🔒 Cipher Tool (`cipher_tool.py`)
- **Caesar Cipher** — classic letter-shift encryption
- **Vigenère Cipher** — keyword-based polyalphabetic cipher
- **Brute-force mode** — tries all 25 Caesar shifts
- Works on any alphabetic text

### 3. #️⃣ Hash Generator (`hash_generator.py`)
- Generates **MD5**, **SHA-1**, **SHA-256**, **SHA-512** hashes
- Supports **file hashing** (integrity verification)
- **Constant-time hash comparison** (prevents timing attacks)

### 4. 🌐 Network Info Tool (`network_info.py`)
- **Domain → IP** resolution using Python socket
- **Reverse DNS** lookup (IP → hostname)
- **Local IP** address detection
- **Port connectivity** checker
- **CIDR / Subnet Calculator** (network, broadcast, hosts)

### 5. 🤫 Text Steganography (`steganography.py`)
- Hides secret messages using **zero-width Unicode characters**
- Invisible to the human eye and most text editors
- Encode and decode messages in any plain text
- Demonstrates **information hiding** without encryption

---

## How to Run

### Python Scripts
```bash
# Navigate to the Python Scripts folder
cd "Sumedh's Personal Project/Python Scripts"

# Run any script directly
python password_checker.py
python cipher_tool.py
python hash_generator.py
python network_info.py
python steganography.py
```

> **Requirements:** Python 3.8+. No external packages needed — all tools use the Python standard library only.

### Web Dashboard
1. Open `Web/index.html` in any modern web browser
2. Click the tab for the tool you want to use
3. All processing is 100% client-side — nothing is sent to any server

---

## Key Concepts Demonstrated

| Concept | Tool |
|---|---|
| Password entropy & information theory | Password Checker |
| Symmetric encryption (substitution ciphers) | Cipher Tool |
| Cryptographic hash functions | Hash Generator |
| DNS & networking fundamentals | Network Info |
| Steganography (information hiding) | Steganography |

---

## Technologies Used
- **Python 3** — `hashlib`, `socket`, `re`, `math`, `os` (stdlib only)
- **HTML5** — Semantic structure, ARIA roles
- **CSS3** — Custom properties, glassmorphism, animations
- **JavaScript (ES2020)** — Web Crypto API, DNS-over-HTTPS fetch

---

*Built as a minor project for Python Programming — Semester 2.*

---

## ⚖️ License & Disclaimer

### Disclaimer
This toolkit is built purely for **educational and defensive learning purposes**. Always obtain explicit written permission before performing any network tests or analysis on systems you do not own. The author assumes no liability for misuse or damage caused by these tools.

### License
This project is licensed under the **MIT License**. See the [LICENSE](file:///c:/Users/desai/OneDrive/Desktop/program%20lang's/python%20lang%20sem2/project/Sumedh's%20Personal%20Project/LICENSE) file in the root directory for full details.

