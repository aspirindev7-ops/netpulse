import socket
import threading
from datetime import datetime
import json

class NetPulse:
    def __init__(self, target):
        self.target = target
        self.open_ports = []
        self.lock = threading.Lock()

    def scan_port(self, port):
        """Attempts to connect to a specific port on the target host."""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((self.target, port))
            if result == 0:
                try:
                    banner = sock.recv(1024).decode().strip()
                except:
                    banner = "No banner available"
                
                with self.lock:
                    self.open_ports.append({"port": port, "service": self.get_service_name(port), "banner": banner})
            sock.close()
        except Exception:
            pass

    def get_service_name(self, port):
        """Returns the common service name for a given port."""
        try:
            return socket.getservbyport(port)
        except:
            return "Unknown Service"

    def run_scanner(self, port_range):
        """Orchestrates the multi-threaded scan."""
        print(f"[*] Starting NetPulse scan on {self.target}")
        print(f"[*] Time started: {datetime.now()}")
        
        threads = []
        for port in port_range:
            t = threading.Thread(target=self.scan_port, args=(port,))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        self.display_results()

    def display_results(self):
        print("\nPORT\tSTATE\tSERVICE\tBANNER")
        for item in self.open_ports:
            print(f"{item['port']}\topen\t{item['service']}\t{item['banner']}")

    def save_to_json(self, filename="scan_results.json"):
        with open(filename, 'w') as f:
            json.dump(self.open_ports, f, indent=4)
        print(f"\n[+] Results saved to {filename}")

if __name__ == "__main__":
    target_ip = input("Enter target IP (e.g., 127.0.0.1): ")
    # Example: Scan common ports
    ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 443, 3389]
    
    scanner = NetPulse(target_ip)
    scanner.run_scanner(ports_to_scan)
    scanner.save_to_json()
