import os
import json
from Crypto.Util.number import getPrime

CONFIG_FILE = "sys_config.json"

if os.path.exists(CONFIG_FILE):
    with open(CONFIG_FILE, "r") as f:
        data = json.load(f)
        p = data['p']
        q = data['q']
        N = data['N']
        PHI = data['PHI']
else:
    p = getPrime(2048)
    q = getPrime(2048)
    N = p * q
    PHI = (p - 1) * (q - 1)
    with open(CONFIG_FILE, "w") as f:
        json.dump({'p': p, 'q': q, 'N': N, 'PHI': PHI}, f)