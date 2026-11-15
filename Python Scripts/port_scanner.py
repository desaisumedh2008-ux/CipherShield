"""
========================================
  TCP PORT SCANNER
  Sumedh's Personal Cybersecurity Project
========================================
A multithreaded network exploration tool to detect open TCP ports
and identify running services on target hosts.
Built using standard library socket and concurrent.futures modules.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
import socket
import sys
import time

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "MS-RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "Oracle",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Proxy",
    8443: "HTTPS-Alt",
    27017: "MongoDB",
}


def get_service_name(port):
    """Return common service name or socket service lookup fallback."""
    if port in COMMON_PORTS:
        return COMMON_PORTS[port]
    try:
        return socket.getservbyport(port, "tcp").upper()
    except (OSError, socket.error):
        return "Unknown"


def parse_port_spec(spec):
    """
    Parse flexible port specifications into a sorted list of unique port ints.
    
    Supported formats:
      - '80' -> [80]
      - '80,443,8080' -> [80, 443, 8080]
      - '20-25' -> [20, 21, 22, 23, 24, 25]
      - 'common' -> list of common ports
    """
    spec_clean = str(spec).strip().lower()
    if not spec_clean:
        raise ValueError("Port specification cannot be empty.")

    if spec_clean in ("common", "default"):
        return sorted(COMMON_PORTS.keys())

    ports = set()
    chunks = spec_clean.split(",")
    for chunk in chunks:
        chunk = chunk.strip()
        if not chunk:
            continue
        if "-" in chunk:
            parts = chunk.split("-")
            if len(parts) != 2:
                raise ValueError(f"Invalid range syntax: '{chunk}'")
            start = int(parts[0].strip())
            end = int(parts[1].strip())
            if start > end:
                start, end = end, start
            for p in range(start, end + 1):
                if 1 <= p <= 65535:
                    ports.add(p)
                else:
                    raise ValueError(f"Port {p} out of range (1-65535).")
        else:
            p = int(chunk)
            if 1 <= p <= 65535:
                ports.add(p)
            else:
                raise ValueError(f"Port {p} out of range (1-65535).")

    if not ports:
        raise ValueError("No valid ports parsed from specification.")
    return sorted(ports)


def scan_port(host, port, timeout=1.0):
    """
    Probe a single TCP port on host.
    
    :return: dict with port, state ('open' or 'closed'), service name
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            is_open = (result == 0)
            return {
                "port": port,
                "state": "open" if is_open else "closed",
                "service": get_service_name(port),
            }
    except Exception:
        return {
            "port": port,
            "state": "closed",
            "service": get_service_name(port),
        }


def scan_ports(host, ports, max_workers=50, timeout=1.0, callback=None):
    """
    Scan a list of ports concurrently using ThreadPoolExecutor.
    
    :param host: Target hostname or IP string
    :param ports: Iterable of port integers
    :param max_workers: Max concurrent worker threads
    :param timeout: Socket timeout per port probe
    :param callback: Optional callable invoked with each completed port dict
    :return: list of all result dicts sorted by port number
    """
    results = []
    # Resolve host first
    try:
        target_ip = socket.gethostbyname(host)
    except socket.gaierror as e:
        raise ValueError(f"Could not resolve host '{host}': {e}")

    workers = min(max_workers, max(1, len(ports)))
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_port = {
            executor.submit(scan_port, target_ip, p, timeout): p for p in ports
        }
        for future in as_completed(future_to_port):
            try:
                res = future.result()
                results.append(res)
                if callback:
                    callback(res)
            except Exception:
                p = future_to_port[future]
                results.append({"port": p, "state": "closed", "service": get_service_name(p)})

    return sorted(results, key=lambda x: x["port"])


def display_menu():
    print("\n" + "=" * 55)
    print("    🔎  CIPHERSHIELD TCP PORT SCANNER")
    print("=" * 55)
    print("  [1] Scan Common Ports (Top 24 Security & Web Ports)")
    print("  [2] Scan Custom Port Range (e.g. 1-1024 or 80-443)")
    print("  [3] Scan Specific Single Port")
    print("  [0] Exit")
    print("=" * 55)


if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! Practice ethical scanning only. 🛡️\n")
            break

        elif choice in ("1", "2", "3"):
            target = input("\n  Enter target hostname or IP (e.g. 127.0.0.1 or scanme.nmap.org): ").strip()
            if not target:
                print("  ❌ Target cannot be empty.")
                continue

            try:
                resolved_ip = socket.gethostbyname(target)
                print(f"  Target resolved: {target} -> {resolved_ip}")
            except socket.gaierror as e:
                print(f"  ❌ Could not resolve target: {e}")
                continue

            if choice == "1":
                port_list = sorted(COMMON_PORTS.keys())
            elif choice == "2":
                spec = input("  Enter port range or list (e.g. 20-100 or 80,443,8080): ").strip()
                try:
                    port_list = parse_port_spec(spec)
                except ValueError as e:
                    print(f"  ❌ {e}")
                    continue
            else:
                p_str = input("  Enter single port number: ").strip()
                try:
                    port_list = parse_port_spec(p_str)
                except ValueError as e:
                    print(f"  ❌ {e}")
                    continue

            print(f"\n  ⏳ Scanning {len(port_list)} port(s) on {resolved_ip}...")
            start_t = time.time()
            all_res = scan_ports(resolved_ip, port_list, max_workers=50, timeout=1.0)
            elapsed = time.time() - start_t

            open_ports = [r for r in all_res if r["state"] == "open"]

            print("\n  " + "-" * 45)
            print("   PORT     STATE    SERVICE")
            print("  " + "-" * 45)
            if open_ports:
                for r in open_ports:
                    print(f"   {r['port']:<8} \033[92mOPEN\033[0m     {r['service']}")
            else:
                print("   No open ports found in scanned range.")
            print("  " + "-" * 45)
            print(f"  Scanned {len(port_list)} ports in {elapsed:.2f}s ({len(open_ports)} open)\n")

        else:
            print("  ❌ Invalid choice. Please choose 0–3.")
