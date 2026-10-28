CIPHERTEXT = "TKFVYI WER__JJRIXIKR VZLLRZVVUPIZOXR .J EH_JMV FVUOFLEEVVEITCEJ}KWV.ECJK KKVPPVC.IKRORZXKTJ{VEJIGV  EO"

def caesar_decrypt(text, shift):
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 - shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)

def solve():
    cols = 6
    num_rows = len(CIPHERTEXT) // cols
    blocks = [CIPHERTEXT[i * num_rows:(i + 1) * num_rows] for i in range(cols)]
    
    # Caesar shift = 17, Column order = [0, 3, 4, 2, 1, 5]
    shift = 17
    col_order = [0, 3, 4, 2, 1, 5]
    
    decrypted_blocks = [caesar_decrypt(b, shift) for b in blocks]
    
    plaintext_rows = []
    for r in range(num_rows):
        row = "".join(decrypted_blocks[c][r] for c in col_order)
        plaintext_rows.append(row)
        
    plaintext = "".join(plaintext_rows)
    print("Full Plaintext:", plaintext)

if __name__ == "__main__":
    solve()