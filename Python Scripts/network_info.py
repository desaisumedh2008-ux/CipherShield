"""
========================================
  NETWORK INFO LOOKUP TOOL
  Sumedh's Personal Cybersecurity Project
========================================
Features:
  - Domain to IP resolution
  - Reverse DNS lookup (IP to hostname)
  - Your current public IP info
  - Port connectivity check
  - Subnet / CIDR info
"""

import socket
import struct
import subprocess
import sys
import os


def resolve_domain(domain):
    """Resolve a domain name to its IP addresses."""
    try:
        results = socket.getaddrinfo(domain, None)
        ips = list(dict.fromkeys(r[4][0] for r in results))  # unique IPs
        return ips
    except socket.gaierror as e:
        raise ValueError(f"Could not resolve '{domain}': {e}")


def reverse_dns(ip):
    """Perform a reverse DNS lookup on an IP address."""
    try:
        hostname = socket.gethostbyaddr(ip)[0]
        return hostname
    except socket.herror:
        return "No reverse DNS record found."


def get_local_ip():
    """Get the local machine's IP address."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "Unable to determine local IP"


def check_port(host, port, timeout=3):
    """Check if a specific port is open on a host."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            return result == 0  # 0 = open
    except Exception:
        return False


import ipaddress


def cidr_info(cidr):
    """Parse CIDR notation and return subnet information."""
    try:
        cidr_str = cidr.strip()
        if "/" not in cidr_str:
            raise ValueError("CIDR notation must include a prefix length (e.g. 192.168.1.0/24)")
        network = ipaddress.IPv4Network(cidr_str, strict=False)
        num_hosts = max(0, network.num_addresses - 2) if network.prefixlen < 31 else 0
        first_host = str(network.network_address + 1) if network.prefixlen < 31 else str(network.network_address)
        last_host = str(network.broadcast_address - 1) if network.prefixlen < 31 else str(network.broadcast_address)

        return {
            "network":     str(network.network_address),
            "broadcast":   str(network.broadcast_address),
            "subnet_mask": str(network.netmask),
            "first_host":  first_host,
            "last_host":   last_host,
            "total_hosts": num_hosts,
            "prefix":      network.prefixlen,
        }
    except Exception as e:
        raise ValueError(f"Invalid CIDR: {e}")


def display_menu():
    print("\n" + "=" * 50)
    print("    🌐 SUMEDH'S NETWORK INFO TOOL")
    print("=" * 50)
    print("  [1] Resolve domain → IP address")
    print("  [2] Reverse DNS lookup (IP → hostname)")
    print("  [3] Show my local IP address")
    print("  [4] Check if a port is open")
    print("  [5] Subnet / CIDR calculator")
    print("  [0] Exit")
    print("=" * 50)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Stay network-aware. 🌐\n")
            break

        elif choice == "1":
            domain = input("  Enter domain (e.g. google.com): ").strip()
            try:
                ips = resolve_domain(domain)
                print(f"\n  ✅ IP addresses for '{domain}':")
                for ip in ips:
                    print(f"     → {ip}")
                print()
            except ValueError as e:
                print(f"\n  ❌ {e}\n")

        elif choice == "2":
            ip = input("  Enter IP address: ").strip()
            hostname = reverse_dns(ip)
            print(f"\n  ✅ Reverse DNS for {ip}: {hostname}\n")

        elif choice == "3":
            local_ip = get_local_ip()
            print(f"\n  ✅ Your local IP address: {local_ip}\n")

        elif choice == "4":
            host = input("  Enter host/domain: ").strip()
            try:
                port = int(input("  Enter port number: ").strip())
                print(f"\n  Checking {host}:{port} ...")
                is_open = check_port(host, port)
                status = "✅ OPEN" if is_open else "❌ CLOSED / FILTERED"
                print(f"  Port {port} is {status}\n")
            except ValueError:
                print("  ❌ Invalid port number.\n")

        elif choice == "5":
            cidr = input("  Enter CIDR notation (e.g. 192.168.1.0/24): ").strip()
            try:
                info = cidr_info(cidr)
                print(f"\n  {'=' * 45}")
                print(f"  CIDR Information for {cidr}")
                print(f"  {'=' * 45}")
                for k, v in info.items():
                    print(f"  {k.replace('_',' ').title():<15}: {v}")
                print(f"  {'=' * 45}\n")
            except ValueError as e:
                print(f"\n  ❌ {e}\n")

        else:
            print("  ❌ Invalid option. Please choose 0–5.")
