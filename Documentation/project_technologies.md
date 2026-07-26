# Cybersecurity Toolkit: Technology Stack Review

This document provides an overview of the technologies and architecture used in the Cybersecurity Toolkit project. The project is split into two main components: a set of standalone **Python scripts** and a **Web-based interactive dashboard**.

## 1. Web Technologies (Frontend)
The web interface (located in the `Web/` folder) provides a sleek, single-page dashboard with a tabbed interface. It is built entirely using standard client-side web technologies, meaning there is no heavy framework (like React or Angular) or backend server required. All processing happens locally in the browser.

*   **HTML5 (`index.html`)**: Used for structuring the dashboard. It uses modern semantic HTML elements (`<section>`, `<nav>`, `<header>`) and accessibility attributes (`role="tabpanel"`, `aria-label`).
*   **Vanilla CSS3 (`CSS/style.css`)**: Handles the styling, layout, and visual aesthetics. It uses CSS Variables (Custom Properties) for consistent theming and modern layout techniques like Flexbox or CSS Grid to achieve the responsive design.
*   **Vanilla JavaScript (`JS/main.js`)**: Powers all the interactivity and client-side logic. It handles the tab switching and implements the core logic for the five web tools:
    *   **Password Strength Analyzer:** Real-time entropy calculation and pattern detection.
    *   **Cipher Tool:** Encryption and decryption (Caesar & Vigenère).
    *   **Hash Generator:** Client-side generation of MD5, SHA-1, SHA-256, and SHA-512 hashes.
    *   **Network Info:** DNS lookups (via a public DoH API like Google's) and CIDR calculations.
    *   **Steganography:** Encoding and decoding hidden messages within text (using zero-width Unicode characters).

## 2. Backend / Command-Line Technologies (Python)
The backend scripts (located in the `Python Scripts/` folder) mirror the functionality of the web tools but are built to be run as standalone command-line utilities.

*   **Python 3 (`*.py`)**: The primary programming language used for the scripts. It relies heavily on Python's robust standard library for cryptography and networking tasks.
    *   **`password_checker.py`**: Analyzes password complexity, likely using regex for pattern matching and math for entropy calculation.
    *   **`cipher_tool.py`**: Implements classical encryption algorithms (Caesar and Vigenère ciphers).
    *   **`hash_generator.py`**: Uses Python's built-in `hashlib` library to generate cryptographic hashes like MD5, SHA-1, SHA-256, etc.
    *   **`network_info.py`**: Interacts with network protocols. It uses the `socket` module for DNS resolution and the `ipaddress` module for CIDR math and subnet calculations.
    *   **`steganography.py`**: Implements text-based steganography, potentially manipulating strings at the binary or Unicode level to hide messages.

## Summary
*   **Web Stack:** HTML5, CSS3, Vanilla JavaScript (100% Client-Side).
*   **Scripting Stack:** Python 3 (CLI utilities).
*   **Core Focus:** Cryptography, hashing, network analysis, and data hiding.
