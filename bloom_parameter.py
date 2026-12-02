import random
import sys
import time
from bloom_filter import BloomFilter

ground_truth = set()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        ground_truth.add(f"{user_id}::{movie_id}")

random.seed(42)

positive_samples = random.sample(sorted(ground_truth), 10000)
negative_samples = set()

while len(negative_samples) < 10000:
    user_id = random.randint(1, 6040)
    movie_id = random.randint(1, 3952)
    item = f"{user_id}::{movie_id}"

    if item not in ground_truth:
        negative_samples.add(item)

parameters = [
    (5000000, 7),
    (10000000, 7),
    (20000000, 7),
    (10000000, 3),
    (10000000, 10)
]

for m, k in parameters:
    bloom = BloomFilter(m, k)
    count = 0

    start = time.perf_counter()

    with open("ratings.dat", "r", encoding="utf-8") as file:
        for line in file:
            user_id, movie_id, rating, timestamp = line.strip().split("::")
            bloom.add(f"{user_id}::{movie_id}")
            count += 1

    elapsed = time.perf_counter() - start

    TP = sum(bloom.contains(item) for item in positive_samples)
    FN = len(positive_samples) - TP
    FP = sum(bloom.contains(item) for item in negative_samples)
    TN = len(negative_samples) - FP

    accuracy = (TP + TN) / 20000 * 100
    fpr = FP / 10000 * 100
    fnr = FN / 10000 * 100
    memory = sys.getsizeof(bloom.bit_array)

    print(f"\nm = {m:,}, k = {k}")
    print(f"정확도: {accuracy:.4f}%")
    print(f"거짓 양성률(FPR): {fpr:.4f}%")
    print(f"거짓 음성률(FNR): {fnr:.4f}%")
    print(f"메모리 사용량: {memory:,} bytes")
    print(f"메모리 사용량: {memory / 1024**2:.4f} MiB")
    print(f"처리 시간: {elapsed:.4f}초")
    print(f"초당 처리량: {count / elapsed:,.2f} records/sec")