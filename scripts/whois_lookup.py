#!/usr/bin/env python3
import sys
import subprocess

def check_whois(domain):
    try:
        result = subprocess.run(['whois', domain], capture_output=True, text=True, check=True)
        print(result.stdout)
    except Exception as e:
        print(f"Error running whois: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python whois_lookup.py <domain>")
        sys.exit(1)
    check_whois(sys.argv[1])