import random
from itertools import combinations

print("===== QUESTION 2: MINHASH ESTIMATION =====")

# STEP 1: Load Documents
docs = {}
for i in range(1, 5):
    with open(f"minhash/D{i}.txt", "r") as f:
        docs[f"D{i}"] = f.read().strip()

# STEP 2: Generate Character 3-grams
def char_kgrams(text, k):
    grams = set()
    for i in range(len(text) - k + 1):
        grams.add(text[i:i+k])
    return grams

kgrams = {}
for name, text in docs.items():
    kgrams[name] = char_kgrams(text, 3)

# STEP 3: Hash Function Generator
def generate_hash_functions(t, m=20011):
    hash_functions = []
    for _ in range(t):
        a = random.randint(1, m-1)
        b = random.randint(0, m-1)
        hash_functions.append((a, b))
    return hash_functions

# STEP 4: Compute MinHash Signature
def compute_minhash_signature(kgram_set, hash_functions, m=20011):
    signature = []
    for a, b in hash_functions:
        min_hash = float('inf')
        for gram in kgram_set:
            h = (a * hash(gram) + b) % m
            if h < min_hash:
                min_hash = h
        signature.append(min_hash)
    return signature

# STEP 5: Estimate Similarity
def estimate_similarity(sig1, sig2):
    matches = 0
    for i in range(len(sig1)):
        if sig1[i] == sig2[i]:
            matches += 1
    return matches / len(sig1)

# STEP 6: Run for Given t Values
t_values = [20, 60, 150, 300, 600]

for t in t_values:
    print(f"\nRunning MinHash with t = {t}")

    hash_funcs = generate_hash_functions(t)

    sig_D1 = compute_minhash_signature(kgrams["D1"], hash_funcs)
    sig_D2 = compute_minhash_signature(kgrams["D2"], hash_funcs)

    approx_sim = estimate_similarity(sig_D1, sig_D2)

    print(f"Estimated Jaccard similarity (D1, D2) = {round(approx_sim, 4)}")
