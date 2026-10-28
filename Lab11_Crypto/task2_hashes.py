#!/usr/bin/env python3
"""
TASK 2 - "Rock You Like a Hash Cat"                            [Easy-Medium]
Lecture topic: Hash functions, password security, hash cracking

An attacker dumped four password hashes from a database (think of the
SQLi -> hash cracking slides). Recover all four passwords.

When you have all four, call unlock([pw1, pw2, pw3, pw4]) - in the order of
the IDs below - and the flag will be revealed. The flag is encrypted with a
key derived from the passwords, so you really do have to crack them.

Files
  * wordlist.txt   a small wordlist (you may also use rockyou.txt on Kali)

Hints
  * Targets 1-3 are unsalted; target 4 is salted (the salt is public and is
    PREPENDED to the password:  sha256(salt + password)).
  * Users are creative, but not THAT creative. Think about the typical
    mutation rules: Capitalise, leetspeak (a->@, o->0, e->3, ...),
    appended digits / years.
  * You are free to use hashcat or john, but writing your own 20-line Python
    cracker is more fun (and is the intended solution).

Run:  python3 task2_hashes.py
"""
import hashlib

TARGETS = [
    {"id": 1, "algo": "md5", "salt": "", "hash": "0d107d09f5bbe40cade3de5c71e9e9b7"},
    {"id": 2, "algo": "sha1", "salt": "", "hash": "dad1e5f4b84d0ada3f2ab71a4e434efe0ef04020"},
    {"id": 3, "algo": "sha256", "salt": "", "hash": "4c8d6c0b67309bfb02fb9147956322e8eeb4342d32ca00de2bb1dddf83ecbb5b"},
    {"id": 4, "algo": "sha256", "salt": "ntnu_salt_2025$", "hash": "433571706156a710382ae3e72e09dadb1da23e75b5f8d7206e561e45a7d32404"},
]

ENC_FLAG = "53ae6f59b24f238bb51f6c2956270edc08d9d5e64e3085540270d7cbac4d4a9f4fbe6d459a4c1b"


def hash_password(algo, password, salt=""):
    return hashlib.new(algo, (salt + password).encode()).hexdigest()


def unlock(passwords):
    """Pass the four cracked passwords (ordered by target id)."""
    key = hashlib.sha256("|".join(passwords).encode()).digest()
    raw = bytes.fromhex(ENC_FLAG)
    flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))
    if flag.startswith(b"NTNU{") and flag.endswith(b"}"):
        print("Correct! Flag:", flag.decode())
    else:
        print("Not quite - at least one password is wrong or in the wrong order.")


if __name__ == "__main__":
    found = {}  # target id -> password
    # TODO: load wordlist.txt, apply mutation rules, hash every candidate
    #       with hash_password() and compare it to each target.
    unlock([found.get(t["id"], "") for t in TARGETS])
