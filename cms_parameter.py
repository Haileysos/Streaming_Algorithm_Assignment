import sys
import time
from count_min_sketch import CountMinSketch

ground_truth = {}

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        ground_truth[movie_id] = ground_truth.get(movie_id, 0) + 1

parameters = [
    (500, 5),
    (2000, 5),
    (5000, 5),
    (2000, 3),
    (2000, 7)
]

for w, d in parameters:
    cms = CountMinSketch(w, d)
    count = 0

    start = time.perf_counter()

    with open("ratings.dat", "r", encoding="utf-8") as file:
        for line in file:
            user_id, movie_id, rating, timestamp = line.strip().split("::")
            cms.add(movie_id)
            count += 1

    elapsed = time.perf_counter() - start

    exact_count = 0
    absolute_errors = []
    relative_errors = []

    for movie_id, actual in ground_truth.items():
        estimated = cms.estimate(movie_id)
        error = abs(estimated - actual)

        if estimated == actual:
            exact_count += 1

        absolute_errors.append(error)
        relative_errors.append(error / actual)

    accuracy = exact_count / len(ground_truth) * 100
    mae = sum(absolute_errors) / len(ground_truth)
    mre = sum(relative_errors) / len(ground_truth) * 100
    max_error = max(absolute_errors)

    memory = sys.getsizeof(cms.table)
    seen = set()

    for row in cms.table:
        memory += sys.getsizeof(row)

        for value in row:
            if id(value) not in seen:
                memory += sys.getsizeof(value)
                seen.add(id(value))

    print(f"\nwidth = {w:,}, depth = {d}")
    print(f"정확 일치율: {accuracy:.4f}%")
    print(f"평균 절대 오차(MAE): {mae:.4f}")
    print(f"평균 상대 오차(MRE): {mre:.4f}%")
    print(f"최대 절대 오차: {max_error}")
    print(f"메모리 사용량: {memory:,} bytes")
    print(f"메모리 사용량: {memory / 1024**2:.4f} MiB")
    print(f"처리 시간: {elapsed:.4f}초")
    print(f"초당 처리량: {count / elapsed:,.2f} records/sec")