from itertools import combinations

print("===== QUESTION 1: K-GRAM GENERATION & JACCARD SIMILARITY =====")

# STEP 1: Load Files
print("\n[STEP 1] Loading Documents...")

docs = {}
for i in range(1, 5):
    with open(f"minhash/D{i}.txt", "r") as f:
        docs[f"D{i}"] = f.read().strip()

for name, text in docs.items():
    print(f"Loaded {name} | Length = {len(text)} characters")

# STEP 2: Define k-gram functions
print("\n[STEP 2] Defining k-gram functions...")

def char_kgrams(text, k):
    grams = set()
    for i in range(len(text) - k + 1):
        grams.add(text[i:i+k])
    return grams

def word_kgrams(text, k):
    words = text.split()
    grams = set()
    for i in range(len(words) - k + 1):
        grams.add(" ".join(words[i:i+k]))
    return grams

# STEP 3: Generate k-grams
print("\n[STEP 3] Generating k-grams...")

kgrams = {
    "char_2": {},
    "char_3": {},
    "word_2": {}
}

for name, text in docs.items():
    kgrams["char_2"][name] = char_kgrams(text, 2)
    kgrams["char_3"][name] = char_kgrams(text, 3)
    kgrams["word_2"][name] = word_kgrams(text, 2)

print("\nUnique k-gram counts per document:")
for typ in kgrams:
    print(f"\n  -> {typ.upper()}")
    for doc in kgrams[typ]:
        print(f"     {doc}: {len(kgrams[typ][doc])} unique k-grams")

# STEP 4: Compute Jaccard
print("\n[STEP 4] Computing Jaccard Similarities...")

def jaccard(a, b):
    return len(a & b) / len(a | b)

results = {}

for typ in kgrams:
    results[typ] = {}
    for d1, d2 in combinations(docs.keys(), 2):
        sim = jaccard(kgrams[typ][d1], kgrams[typ][d2])
        results[typ][(d1, d2)] = sim

print("\nJaccard Similarity Results (All 18 Values):")

for typ in results:
    print(f"\n  -> {typ.upper()}")
    for pair, value in results[typ].items():
        print(f"     {pair}: {round(value, 4)}")

print("\n===== END OF QUESTION 1 =====")
