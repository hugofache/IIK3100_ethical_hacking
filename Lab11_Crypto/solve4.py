import base64
import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

WINDOW_START = 1761264000
WINDOW_END = 1761350400
BLOB = "Ej3Y9JLHHq6fnvNuCyzUY9jXlRBMBxp1mvCYTnZ0uqKWpEdVV6iaRYTjsX5SGkR5TvdvPrq/7ClQdkaJ37h/Jw=="

def generate_key(seed):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(16))

def decrypt(blob_b64, key):
    raw = base64.b64decode(blob_b64)
    iv, ct = raw[:16], raw[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ct), AES.block_size)

def solve():
    for seed in range(WINDOW_START, WINDOW_END):
        key = generate_key(seed)
        try:
            pt = decrypt(BLOB, key)
            if pt.startswith(b"NTNU{"):
                print(f"[+] Found correct seed: {seed}")
                print("Flag:", pt.decode("utf-8"))
                break
        except (ValueError, KeyError):
            continue

if __name__ == "__main__":
    solve()