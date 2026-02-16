import random
from itertools import combinations
from collections import defaultdict
import time

print("===== QUESTION 4: MOVIELENS MINHASH =====")

# STEP 1: Load MovieLens 100K Dataset
print("\n[STEP 1] Loading MovieLens data...")

user_movies = defaultdict(set)

with open("ml-100k/u.data", "r") as f:
    for line in f:
        user, movie, rating, timestamp = line.strip().split("\t")
        user_movies[int(user)].add(int(movie))

users = list(user_movies.keys())

print(f"Total users: {len(users)}")
print(f"Total ratings loaded: {sum(len(v) for v in user_movies.values())}")

# STEP 2: Exact Jaccard Similarity
print("\n[STEP 2] Computing Exact Jaccard Similarities...")

def jaccard(a, b):
    return len(a & b) / len(a | b)

exact_pairs = set()

start = time.time()

for u1, u2 in combinations(users, 2):
    sim = jaccard(user_movies[u1], user_movies[u2])
    if sim >= 0.5:
        exact_pairs.add((u1, u2))

end = time.time()

print(f"Exact computation time: {round(end-start,2)} seconds")
print(f"Number of true similar user pairs (>=0.5): {len(exact_pairs)}")

# STEP 3: MinHash Functions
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

def estimate_similarity(sig1, sig2):
    matches = sum(1 for i in range(len(sig1)) if sig1[i] == sig2[i])
    return matches / len(sig1)

# STEP 4: Run MinHash Experiments
t_values = [50, 100, 200]
runs = 5

for t in t_values:
    print(f"\n===== Running MinHash with t = {t} =====")

    total_fp = 0
    total_fn = 0

    for run in range(runs):
        print(f"Run {run+1}")

        random.seed(run)

        hash_funcs = generate_hash_functions(t)

        signatures = {}
        for user in users:
            signatures[user] = compute_signature(user_movies[user], hash_funcs)

        estimated_pairs = set()

        for u1, u2 in combinations(users, 2):
            est_sim = estimate_similarity(signatures[u1], signatures[u2])
            if est_sim >= 0.5:
                estimated_pairs.add((u1, u2))

        false_positives = len(estimated_pairs - exact_pairs)
        false_negatives = len(exact_pairs - estimated_pairs)

        total_fp += false_positives
        total_fn += false_negatives

    print(f"\nAverage False Positives: {total_fp / runs}")
    print(f"Average False Negatives: {total_fn / runs}")

print("\n===== END OF QUESTION 4 =====")
