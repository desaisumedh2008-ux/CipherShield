"""
========================================
  IMAGE STEGANOGRAPHY (LSB TECHNIQUE)
  Sumedh's Personal Cybersecurity Project
========================================
Hides arbitrary text and Unicode data inside the Least Significant Bits (LSB)
of digital image pixels (PNG, BMP).
The modification is completely invisible to the human eye.

Technique:
  - 32-bit header encoding message byte length
  - Payload encoded into RGB color channels (1 bit per channel per pixel)
  - Lossless formats (PNG) prevent compression artifacts from corrupting bits.
"""

import os
import struct
import sys

try:
    from PIL import Image
    HAS_PILLOW = True
except ImportError:
    HAS_PILLOW = False


def _bytes_to_bits(byte_data):
    """Convert bytes into a list of integer bits (0 or 1)."""
    bits = []
    for b in byte_data:
        for i in range(7, -1, -1):
            bits.append((b >> i) & 1)
    return bits


def _bits_to_bytes(bits):
    """Convert a list of bits back into a bytes object."""
    byte_list = []
    for i in range(0, len(bits), 8):
        byte_chunk = bits[i:i + 8]
        if len(byte_chunk) < 8:
            break
        val = 0
        for bit in byte_chunk:
            val = (val << 1) | bit
        byte_list.append(val)
    return bytes(byte_list)


def get_image_capacity(img):
    """
    Calculate maximum secret message capacity (in bytes) for an image.
    Reserve 4 bytes (32 bits) for message length header.
    """
    if not HAS_PILLOW:
        raise RuntimeError("'Pillow' library is required for image steganography. Install via: pip install Pillow")
    width, height = img.size
    total_bits = width * height * 3  # 3 color channels (R, G, B)
    usable_bits = total_bits - 32
    return max(0, usable_bits // 8)


def encode_image(image_input, secret_message, output_path=None):
    """
    Embed a secret message into an image using LSB encoding.
    
    :param image_input: PIL Image object or path string to image file
    :param secret_message: Text string to hide
    :param output_path: Optional path to save output image (PNG recommended)
    :return: Modified PIL Image object
    """
    if not HAS_PILLOW:
        raise RuntimeError("'Pillow' library is required for image steganography. Install via: pip install Pillow")

    if not secret_message:
        raise ValueError("Secret message cannot be empty.")

    if isinstance(image_input, str):
        img = Image.open(image_input)
    else:
        img = image_input

    # Convert to RGB mode if not already
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")

    secret_bytes = secret_message.encode("utf-8")
    capacity = get_image_capacity(img)
    if len(secret_bytes) > capacity:
        raise ValueError(
            f"Message too large ({len(secret_bytes)} bytes). Max image capacity is {capacity} bytes."
        )

    # 32-bit header (big-endian) followed by payload bits
    header_bytes = struct.pack(">I", len(secret_bytes))
    all_bits = _bytes_to_bits(header_bytes + secret_bytes)

    width, height = img.size
    pixels = img.load()
    bit_idx = 0
    total_bits = len(all_bits)

    for y in range(height):
        for x in range(width):
            if bit_idx >= total_bits:
                break
            px = list(pixels[x, y])
            # Modify R, G, B channels (indices 0, 1, 2)
            for c in range(3):
                if bit_idx < total_bits:
                    px[c] = (px[c] & ~1) | all_bits[bit_idx]
                    bit_idx += 1
            pixels[x, y] = tuple(px)
        if bit_idx >= total_bits:
            break

    if output_path:
        img.save(output_path, format="PNG")

    return img


def decode_image(image_input):
    """
    Extract a hidden message from an LSB-encoded image.
    
    :param image_input: PIL Image object or path string to image file
    :return: Decoded string or None if no valid message found
    """
    if not HAS_PILLOW:
        raise RuntimeError("'Pillow' library is required for image steganography. Install via: pip install Pillow")

    if isinstance(image_input, str):
        img = Image.open(image_input)
    else:
        img = image_input

    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")

    width, height = img.size
    pixels = img.load()
    bits = []

    # First read 32 bits for the length header
    for y in range(height):
        for x in range(width):
            px = pixels[x, y]
            for c in range(3):
                bits.append(px[c] & 1)
                if len(bits) == 32:
                    break
            if len(bits) == 32:
                break
        if len(bits) == 32:
            break

    if len(bits) < 32:
        return None

    header_bytes = _bits_to_bytes(bits)
    message_len = struct.unpack(">I", header_bytes)[0]

    max_possible_bytes = (width * height * 3 - 32) // 8
    if message_len <= 0 or message_len > max_possible_bytes:
        return None

    total_needed_bits = 32 + (message_len * 8)
    all_bits = []

    for y in range(height):
        for x in range(width):
            px = pixels[x, y]
            for c in range(3):
                all_bits.append(px[c] & 1)
                if len(all_bits) == total_needed_bits:
                    break
            if len(all_bits) == total_needed_bits:
                break
        if len(all_bits) == total_needed_bits:
            break

    if len(all_bits) < total_needed_bits:
        return None

    payload_bits = all_bits[32:total_needed_bits]
    payload_bytes = _bits_to_bytes(payload_bits)

    try:
        return payload_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return None


def display_menu():
    print("\n" + "=" * 55)
    print("    🖼️  CIPHERSHIELD IMAGE STEGANOGRAPHY (LSB)")
    print("=" * 55)
    print("  [1] Hide Message inside Image (PNG/BMP)")
    print("  [2] Reveal Message from Image")
    print("  [3] Check Image Secret Storage Capacity")
    print("  [0] Exit")
    print("=" * 55)


if __name__ == "__main__":
    if not HAS_PILLOW:
        print("\n  ❌ 'Pillow' library is required for Image Steganography.")
        print("  Please install it by running: pip install Pillow\n")
        sys.exit(1)

    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Your visual secrets are safe. 🛡️\n")
            break

        elif choice == "1":
            inp_path = input("\n  Enter cover image path (PNG/BMP/JPG): ").strip().strip('"')
            if not os.path.exists(inp_path):
                print("  ❌ Image file not found.")
                continue
            secret = input("  Enter secret message to embed: ").strip()
            out_path = input("  Enter output image path (default 'stego_output.png'): ").strip().strip('"') or "stego_output.png"
            try:
                encode_image(inp_path, secret, out_path)
                print(f"\n  ✅ Message hidden successfully! Output saved to: {out_path}\n")
            except Exception as e:
                print(f"\n  ❌ Error: {e}\n")

        elif choice == "2":
            inp_path = input("\n  Enter stego image path to analyze: ").strip().strip('"')
            if not os.path.exists(inp_path):
                print("  ❌ Image file not found.")
                continue
            try:
                secret = decode_image(inp_path)
                if secret is not None:
                    print("\n  🔓 Secret message discovered. Keep it private and avoid sharing this output.\n")
                else:
                    print("\n  ℹ️ No hidden message detected or invalid encoding header.\n")
            except Exception as e:
                print(f"\n  ❌ Error: {e}\n")

        elif choice == "3":
            inp_path = input("\n  Enter image path to check capacity: ").strip().strip('"')
            if not os.path.exists(inp_path):
                print("  ❌ Image file not found.")
                continue
            try:
                img = Image.open(inp_path)
                cap = get_image_capacity(img)
                w, h = img.size
                print(f"\n  Dimensions: {w}x{h} px | Pixels: {w*h:,}")
                print(f"  Max secret message capacity: {cap:,} bytes (~{cap/1024:.1f} KB)\n")
            except Exception as e:
                print(f"\n  ❌ Error: {e}\n")

        else:
            print("  ❌ Invalid choice. Please choose 0–3.")
