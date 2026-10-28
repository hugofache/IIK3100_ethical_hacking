#!/usr/bin/env python3
"""
TASK 3 - "Tiny Primes, Big Problems"                           [Medium]
Lecture topic: RSA algorithm, key generation, factoring

A careless developer copied the "RSA Key Generation" slide and used primes
that are WAY too small. The flag was encrypted with textbook RSA
(no padding):

    * the flag was split into 6-byte chunks (the last chunk was padded with
      NUL bytes, b"\x00", to 6 bytes)
    * every chunk m (big-endian integer) was encrypted as  c = m^e mod n

Recover the flag (format NTNU{...}).

Hints
  * n is only about 49 bits. How long would it take to factor it?
  * Once you have p and q: phi = (p-1)(q-1),  d = e^-1 mod phi
    (Python 3.8+:  pow(e, -1, phi))
  * Convert the decrypted integers back to bytes with int.to_bytes(6, "big")

Run:  python3 task3_rsa.py
"""

n = 889970796180013
e = 65537

ciphertext = [
    283355017161443,
    300083924892126,
    15528015238632,
    591455819941687,
    491941932604380,
]


if __name__ == "__main__":
    print("n =", n, f"({n.bit_length()} bits)")
    print("e =", e)
    print("blocks =", len(ciphertext))
    # TODO: factor n, compute d, decrypt every block, print the flag
