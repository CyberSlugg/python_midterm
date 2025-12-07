#!/usr/bin/env python3
"""
TCP port scanner for midterm.
Scans a port ranges and reports all open ports.
"""

import socket
import time


class PortScanner:
    """Class-based port scanner, similar to the one from the video."""

    def __init__(self, host):
        """
        Store the target host and prepare a place to save open ports.
        host: hostname or IP address (str)
        """
        self.host = host
        self.open_ports = []

    def is_port_open(self, port, timeout=0.5):
        """
        Check if a single port is open.

        Returns True if open, False otherwise.
        """
        # Create a TCP socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set a timeout so we don't wait forever
        sock.settimeout(timeout)

        try:
            # connect_ex returns 0 if connection succeeds, or an error code otherwise
            result = sock.connect_ex((self.host, port))
            return result == 0
        except socket.error:
            # Any socket error, treat as closed/unreachable
            return False
        finally:
            sock.close()

    def scan(self, start_port, end_port, delay=0.1):
        """
        Scan from start_port to end_port (inclusive).

        delay: time to sleep between port checks (in seconds)
        """
        print(f"[SCANNER] Scanning {self.host} from port {start_port} to {end_port}...")
        self.open_ports = []  # reset open ports for each run

        for port in range(start_port, end_port + 1):
            # Optional delay to be polite and avoid hammering the host
            time.sleep(delay)

            if self.is_port_open(port):
                print(f"[SCANNER] Port {port} is OPEN")
                self.open_ports.append(port)
            else:
                print(f"[SCANNER] Port {port} is closed")

        print("[SCANNER] Scan complete.")
        if self.open_ports:
            print("[SCANNER] Open ports:", self.open_ports)
        else:
            print("[SCANNER] No open ports found in this range.")


def get_int_input(prompt):
    """
    Helper to get an integer from the user with basic error handling.
    Keeps asking until a valid int is entered.
    """
    while True:
        value_str = input(prompt)
        try:
            value = int(value_str)
            return value
        except ValueError:
            print("[ERROR] Please enter a valid integer number.")


def main():
    print("=== Simple Port Scanner (Midterm) ===")
    print("NOTE: You are only allowed to scan 127.0.0.1 and scanme.nmap.org\n")

    host = input("Enter host (127.0.0.1 or scanme.nmap.org): ").strip()

    # Legal / allowed host check
    if host not in ("127.0.0.1", "localhost", "scanme.nmap.org"):
        print("[ERROR] Host not allowed. Only 127.0.0.1 / localhost / scanme.nmap.org are permitted.")
        return

    # Get port range with basic validation
    start_port = get_int_input("Enter start port (e.g., 20): ")
    end_port = get_int_input("Enter end port (e.g., 1024): ")

    # Validate port numbers
    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("[ERROR] Invalid port range. Ports must be between 1 and 65535, and start <= end.")
        return

    # Create scanner and run scan
    try:
        scanner = PortScanner(host)
        scanner.scan(start_port, end_port, delay=0.1)
    except socket.gaierror as e:
        # Hostname resolution error
        print(f"[ERROR] Could not resolve host '{host}': {e}")
    except Exception as e:
        # Catch-all for unexpected errors
        print(f"[ERROR] Unexpected error during scan: {e}")


if __name__ == "__main__":
    main()
