import time
from count_min_sketch import CountMinSketch

# Count-Min Sketch 처리 시간 측정
cms = CountMinSketch(2000, 5)
count = 0

start = time.perf_counter()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        cms.add(movie_id)
        count += 1

cms_time = time.perf_counter() - start

# Ground Truth 처리 시간 측정
ground_truth = {}

start = time.perf_counter()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        ground_truth[movie_id] = ground_truth.get(movie_id, 0) + 1

truth_time = time.perf_counter() - start

print("전체 처리 레코드 수:", count)
print(f"Count-Min Sketch 처리 시간: {cms_time:.4f}초")
print(f"Ground Truth 처리 시간: {truth_time:.4f}초")
print(f"Count-Min Sketch 초당 처리량: {count / cms_time:,.2f} records/sec")
print(f"Ground Truth 초당 처리량: {count / truth_time:,.2f} records/sec")