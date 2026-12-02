import random
from bloom_filter import BloomFilter

bloom = BloomFilter(10000000, 7)
ground_truth = set()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"

        bloom.add(item)
        ground_truth.add(item)

random.seed(42)

positive_samples = random.sample(sorted(ground_truth), 10000)

negative_samples = set()

while len(negative_samples) < 10000:
    user_id = random.randint(1, 6040)
    movie_id = random.randint(1, 3952)
    item = f"{user_id}::{movie_id}"

    if item not in ground_truth:
        negative_samples.add(item)

TP = sum(bloom.contains(item) for item in positive_samples)
FN = len(positive_samples) - TP

FP = sum(bloom.contains(item) for item in negative_samples)
TN = len(negative_samples) - FP

accuracy = (TP + TN) / (TP + TN + FP + FN) * 100
fpr = FP / (FP + TN) * 100
fnr = FN / (FN + TP) * 100

print("True Positive:", TP)
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)
print(f"정확도: {accuracy:.4f}%")
print(f"거짓 양성률(FPR): {fpr:.4f}%")
print(f"거짓 음성률(FNR): {fnr:.4f}%")