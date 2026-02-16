import random
from itertools import combinations
from collections import defaultdict
import time

print("===== QUESTION 5: LSH ON MOVIELENS =====")

# STEP 1: Load Dataset
user_movies = defaultdict(set)

with open("ml-100k/u.data", "r") as f:
    for line in f:
        user, movie, rating, timestamp = line.strip().split("\t")
        user_movies[int(user)].add(int(movie))

users = list(user_movies.keys())

def jaccard(a, b):
    return len(a & b) / len(a | b)

# STEP 2: Exact Similarities for threshold
def compute_exact_pairs(threshold):
    exact_pairs = set()
    for u1, u2 in combinations(users, 2):
        if jaccard(user_movies[u1], user_movies[u2]) >= threshold:
            exact_pairs.add((u1, u2))
    return exact_pairs

# STEP 3: MinHash
def generate_hash_functions(t, m=200003):
    hash_functions = []
    for _ in range(t):
        a = random.randint(1, m-1)
        b = random.randint(0, m-1)
        hash_functions.append((a, b))
    return hash_functions

def compute_signature(movie_set, hash_functions, m=200003):
    signature = []
    for a, b in hash_functions:
        min_hash = float('inf')
        for movie in movie_set:
            h = (a * movie + b) % m
            if h < min_hash:
                min_hash = h
        signature.append(min_hash)
    return signature

# STEP 4: LSH Candidate Generation
def lsh_candidates(signatures, r, b):
    buckets = defaultdict(list)

    for user, sig in signatures.items():
        for band in range(b):
            start = band * r
            end = start + r
            band_tuple = tuple(sig[start:end])
            buckets[(band, band_tuple)].append(user)

    candidates = set()

    for bucket_users in buckets.values():
        if len(bucket_users) > 1:
            for pair in combinations(bucket_users, 2):
                candidates.add(tuple(sorted(pair)))

    return candidates

# STEP 5: Run Experiments
configs = [
    (50, 5, 10),
    (100, 5, 20),
    (200, 5, 40),
    (200, 10, 20)
]

thresholds = [0.6, 0.8]

runs = 5

for threshold in thresholds:
    print(f"\n===== Threshold = {threshold} =====")

    exact_pairs = compute_exact_pairs(threshold)
    print(f"True similar pairs: {len(exact_pairs)}")

    for t, r, b in configs:
        print(f"\n--- t={t}, r={r}, b={b} ---")

        total_fp = 0
        total_fn = 0

        for run in range(runs):
            random.seed(run)

            hash_funcs = generate_hash_functions(t)

            signatures = {}
            for user in users:
                signatures[user] = compute_signature(user_movies[user], hash_funcs)

            candidates = lsh_candidates(signatures, r, b)

            false_positives = len(candidates - exact_pairs)
            false_negatives = len(exact_pairs - candidates)

            total_fp += false_positives
            total_fn += false_negatives

        print(f"Average False Positives: {total_fp / runs}")
        print(f"Average False Negatives: {total_fn / runs}")

print("\n===== END OF QUESTION 5 =====")
