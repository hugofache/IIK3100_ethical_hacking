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
    key = hashlib.sha256("|".join(passwords).encode()).digest()
    raw = bytes.fromhex(ENC_FLAG)
    flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))
    if flag.startswith(b"NTNU{") and flag.endswith(b"}"):
        print("Correct! Flag:", flag.decode())
    else:
        print("Not quite - at least one password is wrong or in the wrong order.")

def generate_mutations(word):
    word = word.strip()
    if not word:
        return set()
    
    candidates = {
        word,
        word.capitalize(),
        word.upper(),
        word.lower(),
    }
    
    # Common suffixes
    suffixes = ["1", "123", "2025", "!", "2024"]
    base_set = list(candidates)
    for w in base_set:
        for s in suffixes:
            candidates.add(w + s)
            
    # Leetspeak rules
    leet_map = {'a': '@', 'e': '3', 'i': '1', 'o': '0', 's': '$', 't': '7'}
    leet_words = set()
    for w in candidates:
        lw = "".join(leet_map.get(ch.lower(), ch) for ch in w)
        leet_words.add(lw)
        
    candidates.update(leet_words)
    return candidates

def solve():
    with open("wordlist.txt", "r") as f:
        raw_words = f.read().splitlines()
        
    all_candidates = set()
    for w in raw_words:
        all_candidates.update(generate_mutations(w))
        
    unresolved = {t["id"]: t for t in TARGETS}
    found = {}
    
    for cand in all_candidates:
        if not unresolved:
            break
        for tid, t in list(unresolved.items()):
            h = hash_password(t["algo"], cand, t["salt"])
            if h == t["hash"]:
                print(f"[+] Target {tid} Cracked: {cand}")
                found[tid] = cand
                del unresolved[tid]
                
    pw_list = [found.get(t["id"], "") for t in TARGETS]
    unlock(pw_list)

if __name__ == "__main__":
    solve()