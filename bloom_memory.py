import sys
from bloom_filter import BloomFilter

bloom = BloomFilter(10000000, 7)
ground_truth = set()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"

        bloom.add(item)
        ground_truth.add(item)

bloom_memory = sys.getsizeof(bloom.bit_array)

truth_memory = sys.getsizeof(ground_truth) + sum(
    sys.getsizeof(item) for item in ground_truth
)

reduction = (1 - bloom_memory / truth_memory) * 100

print(f"Bloom Filter 메모리: {bloom_memory:,} bytes")
print(f"Ground Truth 메모리: {truth_memory:,} bytes")
print(f"Bloom Filter 메모리: {bloom_memory / 1024**2:.4f} MiB")
print(f"Ground Truth 메모리: {truth_memory / 1024**2:.4f} MiB")
print(f"메모리 절감률: {reduction:.4f}%")