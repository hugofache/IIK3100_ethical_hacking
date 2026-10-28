#!/usr/bin/env python3
"""
TASK 1 - "Caesar's Column"                                     [Easy]
Lecture topic: Classical Cryptography (substitution + transposition)

A message was protected with TWO classical ciphers, applied in this order:

    1. Columnar transposition  (keyword = 6 DIFFERENT letters, unknown)
    2. Caesar cipher           (shift between 1 and 25, unknown)

The full encryption code is below. The ciphertext is at the bottom.
Your job: recover the plaintext. The flag has the format NTNU{...}

Hints
  * Only the letters A-Z are shifted by the Caesar step. Everything else stays.
  * The plaintext is upper-case English. The transposition was padded with 'X'.
  * A 6-letter keyword only has 6! = 720 possible column orders.
  * Think about how many total (order, shift) combinations exist, and how you
    could recognise the right one automatically.
  * Careful: finding "NTNU{" is NOT enough - swapping two columns that do not
    touch the flag leaves the flag readable but the rest garbled. Score every
    candidate (e.g. count common English words like THE / IS / AFTER) and keep
    the best one.

Run:  python3 task1_classical.py
"""

def caesar(text, shift):
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


def columnar_encrypt(text, key, pad_char="X"):
    cols = len(key)
    while len(text) % cols:
        text += pad_char
    rows = [text[i:i + cols] for i in range(0, len(text), cols)]
    # columns are read in alphabetical order of the key letters
    order = sorted(range(cols), key=lambda i: (key[i], i))
    return "".join(row[c] for c in order for row in rows)


def encrypt(plaintext, key, shift):
    return caesar(columnar_encrypt(plaintext, key), shift)


CIPHERTEXT = "TKFVYI WER__JJRIXIKR VZLLRZVVUPIZOXR .J EH_JMV FVUOFLEEVVEITCEJ}KWV.ECJK KKVPPVC.IKRORZXKTJ{VEJIGV  EO"


if __name__ == "__main__":
    print("Ciphertext:", CIPHERTEXT)
    # TODO: write columnar_decrypt(), then search over (column order, shift)
    #       until you find a plaintext that contains the flag.
