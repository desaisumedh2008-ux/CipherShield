# Cybersecurity Toolkit: Technology Stack Review

This document provides an overview of the technologies and architecture used in the Cybersecurity Toolkit project. The project is split into two main components: a set of standalone **Python scripts** and a **Web-based interactive dashboard**.

## 1. Web Technologies (Frontend)
The web interface (located in the `Web/` folder) provides a sleek, single-page dashboard with a tabbed interface. It is built entirely using standard client-side web technologies, meaning there is no heavy framework (like React or Angular) or backend server required. All processing happens locally in the browser.

*   **HTML5 (`index.html`)**: Used for structuring the dashboard. It uses modern semantic HTML elements (`<section>`, `<nav>`, `<header>`) and accessibility attributes (`role="tabpanel"`, `aria-label`).
*   **Vanilla CSS3 (`CSS/style.css`)**: Handles the styling, layout, and visual aesthetics. It uses CSS Variables (Custom Properties) for consistent theming and modern layout techniques like Flexbox or CSS Grid to achieve the responsive design.
*   **Vanilla JavaScript (`JS/main.js`)**: Powers all the interactivity and client-side logic. It handles the tab switching and implements the core logic for the web tools:
    *   **Password Strength Analyzer:** Real-time entropy calculation and pattern detection (short passwords capped at score 2/10).
    *   **Password Generator:** Cryptographically secure generation via Web Crypto API with custom constraints.
    *   **Password Breach Checker:** Client-side privacy-preserving lookup against Have I Been Pwned API via k-anonymity (transmits 5-char SHA-1 prefix only).
    *   **Cipher Tool:** Encryption and decryption (Caesar & Vigenère).
    *   **Hash Generator:** Client-side generation of MD5, SHA-1, SHA-256, and SHA-512 hashes with hash comparison and dictionary-based hash cracking.
    *   **Network Info:** DNS lookups (via Google DoH API) and RFC-compliant CIDR calculations (octet validation 0–255).
    *   **Port Scanner Simulator:** Port explorer probing web services and common network services.
    *   **Text Steganography:** UTF-8–aware encoding and decoding of hidden messages (using `TextEncoder`/`TextDecoder` and zero-width Unicode characters).
    *   **Image Steganography:** Client-side spatial LSB encoding and decoding of secret messages into PNG image pixels via HTML5 Canvas.
    *   **2FA / OTP Authenticator:** RFC 6238 TOTP engine with Web Crypto HMAC-SHA1, live countdown bar, Base32 key generation, and token validation.
    *   **Blockchain & Proof-of-Work:** Interactive ledger using Web Crypto SHA-256 block linking, difficulty-based mining, and tamper-detection visualization.
    *   **Encoder/Decoder:** Base64 and URL encoding/decoding.
    *   **Diff Tool:** Color-coded text comparison with additions and deletions.

## 2. Backend / Command-Line Technologies (Python)
The backend scripts (located in the `Python Scripts/` folder) mirror the functionality of the web tools but are built to be run as standalone command-line utilities.

*   **Python 3 (`*.py`)**: The primary programming language used for the scripts. It relies heavily on Python's robust standard library for cryptography and networking tasks.
    *   **`password_checker.py`**: Analyzes password complexity using regex for pattern matching and `math.log2` for entropy calculation. Short passwords (< 6 chars) capped at score 2/10.
    *   **`password_generator.py`**: Generates cryptographically secure passwords via the `secrets` module with custom length and character constraints.
    *   **`breach_checker.py`**: Queries Have I Been Pwned database using the k-Anonymity model and `urllib.request`.
    *   **`cipher_tool.py`**: Implements classical cipher demonstrations (Caesar and Vigenère) plus AES-GCM and RSA via optional `pycryptodome`; DES has been removed.
    *   **`hash_generator.py`**: Uses Python's `hashlib` for hash generation and `hmac.compare_digest` for constant-time hash verification. Includes dictionary-based hash cracking.
    *   **`network_info.py`**: Uses the `socket` module for DNS resolution and the `ipaddress` module for RFC-compliant CIDR/subnet calculations.
    *   **`port_scanner.py`**: Multithreaded TCP port scanner leveraging `socket` and `concurrent.futures.ThreadPoolExecutor`.
    *   **`steganography.py`**: Implements UTF-8–aware text steganography using zero-width Unicode characters.
    *   **`image_steganography.py`**: Spatial-domain LSB steganography in images using the Python Imaging Library (`Pillow`).
    *   **`otp_generator.py`**: RFC 6238 TOTP / RFC 4226 HOTP generator with HMAC-SHA1, dynamic truncation, and time-drift verification.
    *   **`blockchain_demo.py`**: Cryptographic blockchain ledger with SHA-256 chaining, proof-of-work consensus mining, and tamper detection.
    *   **`encoder_decoder.py`**: Provides Base64 and URL encoding/decoding.
    *   **`subnet_calculator.py`**: Dedicated IP subnet calculator utility.
    *   **`diff_tool.py`**: Text and file comparison using Python's `difflib`.

## Summary
*   **Web Stack:** HTML5, CSS3, Vanilla JavaScript (100% Client-Side).
*   **Scripting Stack:** Python 3 (CLI utilities).
*   **Core Focus:** Cryptography, hashing, network analysis, and data hiding.
