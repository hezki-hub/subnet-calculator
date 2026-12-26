# Subnet Calculator (Python CLI)

A lightweight command-line IPv4 subnet calculator for everyday use built in pure Python with zero external dependencies. Takes an IP address in CIDR notation and calculates the subnet mask, network address, broadcast address, usable host range, and total usable hosts—with optional CSV export.

## Features
- Input validation for IPv4 octets (`0–255`) and CIDR prefix (`0–32`)
- Binary-based subnetting logic (no external libraries)
- Handles standard subnets as well as `/31` and `/32` edge cases
- Optional export to `history.csv`

## Usage
```bash
python subnet_calc.py