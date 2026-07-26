"""
========================================
  SUBNET CALCULATOR
  Sumedh's Personal Cybersecurity Project
========================================
Calculates network information from an IP address and CIDR prefix.
"""

import ipaddress

def calculate_subnet(ip_with_cidr):
    """Calculates subnet details given an IP and CIDR mask (e.g. 192.168.1.1/24)"""
    try:
        network = ipaddress.IPv4Network(ip_with_cidr, strict=False)
        return {
            "Network Address": str(network.network_address),
            "Broadcast Address": str(network.broadcast_address),
            "Netmask": str(network.netmask),
            "Total Hosts": network.num_addresses,
            "Usable Hosts": network.num_addresses - 2 if network.num_addresses > 2 else 0
        }
    except ValueError as e:
        return {"error": str(e)}

def display_menu():
    print("\n" + "=" * 50)
    print("    🌐 SUMEDH'S SUBNET CALCULATOR")
    print("=" * 50)
    print("  [1] Calculate Subnet")
    print("  [0] Exit")
    print("=" * 50)

if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Keep routing safely. 🌐\n")
            break
        elif choice == "1":
            ip_input = input("  Enter IP with CIDR (e.g., 192.168.1.1/24): ").strip()
            result = calculate_subnet(ip_input)
            
            if "error" in result:
                print(f"\n  [!] Invalid input: {result['error']}")
            else:
                print("\n  " + "-" * 40)
                for key, value in result.items():
                    print(f"  {key:<20}: {value}")
                print("  " + "-" * 40)
        else:
            print("\n  [!] Invalid choice.")
