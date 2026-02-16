import random
from itertools import combinations
import math

print("===== QUESTION 3: LSH =====")

# STEP 1: Load Documents
docs = {}
for i in range(1, 5):
    with open(f"minhash/D{i}.txt", "r") as f:
        docs[f"D{i}"] = f.read().strip()

# STEP 2: Generate Character 3-grams
def char_kgrams(text, k):
    return set(text[i:i+k] for i in range(len(text) - k + 1))

kgrams = {}
for name, text in docs.items():
    kgrams[name] = char_kgrams(text, 3)

# STEP 3: MinHash Setup (t = 160)
t = 160
m = 20011
random.seed(42)

def generate_hash_functions(t, m=20011):
    hash_functions = []
    for _ in range(t):
        a = random.randint(1, m-1)
        b = random.randint(0, m-1)
        hash_functions.append((a, b))
    return hash_functions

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

hash_funcs = generate_hash_functions(t)

signatures = {}
for doc in kgrams:
    signatures[doc] = compute_minhash_signature(kgrams[doc], hash_funcs)

# STEP 4: Choose LSH Parameters
r = 8
b = 20   # because 8 * 20 = 160
tau = 0.7

print(f"\nUsing r = {r}, b = {b}")
print(f"Threshold tau = {tau}")

# STEP 5: Exact Jaccard (for S-curve)
def jaccard(a, b):
    return len(a & b) / len(a | b)

exact_sim = {}
for d1, d2 in combinations(kgrams.keys(), 2):
    exact_sim[(d1, d2)] = jaccard(kgrams[d1], kgrams[d2])

# STEP 6: S-curve Probability
def s_curve_probability(s, r, b):
    return 1 - (1 - s**r)**b

print("\nProbability of being candidate pair:")

for pair, s in exact_sim.items():
    prob = s_curve_probability(s, r, b)
    print(f"{pair}: similarity = {round(s,4)}, probability = {round(prob,4)}")
