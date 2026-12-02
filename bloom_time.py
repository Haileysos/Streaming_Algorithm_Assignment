import time
from bloom_filter import BloomFilter

# Bloom Filter 처리 시간 측정
bloom = BloomFilter(10000000, 7)
count = 0

start = time.perf_counter()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"
        bloom.add(item)
        count += 1

bloom_time = time.perf_counter() - start

# Ground Truth 처리 시간 측정
ground_truth = set()

start = time.perf_counter()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"
        ground_truth.add(item)

truth_time = time.perf_counter() - start

print("전체 처리 레코드 수:", count)
print(f"Bloom Filter 처리 시간: {bloom_time:.4f}초")
print(f"Ground Truth 처리 시간: {truth_time:.4f}초")
print(f"Bloom Filter 초당 처리량: {count / bloom_time:,.2f} records/sec")
print(f"Ground Truth 초당 처리량: {count / truth_time:,.2f} records/sec")