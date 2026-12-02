import sys
from count_min_sketch import CountMinSketch

cms = CountMinSketch(2000, 5)
ground_truth = {}

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")

        cms.add(movie_id)
        ground_truth[movie_id] = ground_truth.get(movie_id, 0) + 1

cms_memory = sys.getsizeof(cms.table) + sum(
    sys.getsizeof(row) for row in cms.table
)

truth_memory = sys.getsizeof(ground_truth) + sum(
    sys.getsizeof(key) for key in ground_truth
)

# 공유되는 정수 객체의 중복 계산 방지
cms_values = {
    id(value): value for row in cms.table for value in row
}
truth_values = {
    id(value): value for value in ground_truth.values()
}

cms_memory += sum(sys.getsizeof(value) for value in cms_values.values())
truth_memory += sum(sys.getsizeof(value) for value in truth_values.values())

reduction = (1 - cms_memory / truth_memory) * 100

print(f"Count-Min Sketch 메모리: {cms_memory:,} bytes")
print(f"Ground Truth 메모리: {truth_memory:,} bytes")
print(f"Count-Min Sketch 메모리: {cms_memory / 1024**2:.4f} MiB")
print(f"Ground Truth 메모리: {truth_memory / 1024**2:.4f} MiB")
print(f"메모리 절감률: {reduction:.4f}%")