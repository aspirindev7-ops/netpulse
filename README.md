# NetPulse: Python Network Scanner & Analyzer

A multi-threaded network diagnostic tool that combines core networking concepts with modern Python programming. This project showcases proficiency in socket programming, multi-threading, and network security analysis.

## Features
- **ARP Discovery:** Identifies active devices on the local network.
- **Service/Port Scanner:** Checks for open ports and identifies common services (HTTP, SSH, FTP, etc.).
- **Banner Grabbing:** Extracts service information from open ports.
- **Multi-threaded Execution:** High-speed scanning using Python's `threading` module.
- **JSON Export:** Save scan results for further analysis.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** `socket`, `threading`, `subprocess`, `json`

## How to Use
1. Clone the repository.
2. Run the script with administrative privileges (required for raw socket access in some OS).
3. Enter the target IP range or hostname.

```bash
python netpulse.py
```

