import math

n = 889970796180013
e = 65537

ciphertext = [
    283355017161443,
    300083924892126,
    15528015238632,
    591455819941687,
    491941932604380,
]

def factor(n):
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return i, n // i
    raise ValueError("Failed to factor n")

def solve():
    p, q = factor(n)
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    
    plaintext_bytes = bytearray()
    for c in ciphertext:
        m = pow(c, d, n)
        plaintext_bytes.extend(m.to_bytes(6, "big"))
        
    flag = plaintext_bytes.rstrip(b"\x00").decode("utf-8")
    print("Flag:", flag)

if __name__ == "__main__":
    solve()