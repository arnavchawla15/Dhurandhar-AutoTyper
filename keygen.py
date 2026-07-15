"""
keygen.py — Run this on YOUR Windows laptop to generate license keys for buyers.
Usage:
    python keygen.py        → generates 1 key
    python keygen.py 10     → generates 10 keys
"""

import hashlib
import random
import string
import sys

SECRET_SALT = "Dhurandhar-autotyper-heheheheheproject2026-NGIS" 


def generate_key() -> str:
    prefix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    suffix = hashlib.sha256(f"{SECRET_SALT}{prefix}".encode()).hexdigest()[:12].upper()
    raw = prefix + suffix
    return '-'.join([raw[i:i+4] for i in range(0, 20, 4)])


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    print(f"\nDhurandhar Autotyper — License Keys ({count} generated):\n")
    for i in range(count):
        print(f"  {i+1:>3}.  {generate_key()}")
    print()
