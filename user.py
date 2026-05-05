import random
import os
from Crypto.Util.number import inverse, GCD
from config import N, PHI

def issue_keypair():
    while True:
        e = random.randint(2**32, 2**64)
        if GCD(e, PHI) == 1:
            try:
                d = inverse(e, PHI)
                return e, d
            except ValueError:
                continue

def register_user():
    e, d = issue_keypair()
    print(f"public key: {e}")
    print(f"private key: {d}")
    
    with open("public_key.txt", "a") as f:
        f.write(f"{e}\n")

if __name__ == "__main__":
    if not os.path.exists("public_key.txt"):
        open("public_key.txt", "w").close()
    register_user()