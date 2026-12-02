from count_min_sketch import CountMinSketch

cms = CountMinSketch(2000, 5)
ground_truth = {}

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")

        cms.add(movie_id)
        ground_truth[movie_id] = ground_truth.get(movie_id, 0) + 1

absolute_errors = []
relative_errors = []
exact_count = 0

for movie_id, actual in ground_truth.items():
    estimated = cms.estimate(movie_id)

    absolute_error = abs(estimated - actual)
    relative_error = absolute_error / actual * 100

    absolute_errors.append(absolute_error)
    relative_errors.append(relative_error)

    if estimated == actual:
        exact_count += 1

mae = sum(absolute_errors) / len(ground_truth)
mre = sum(relative_errors) / len(ground_truth)
accuracy = exact_count / len(ground_truth) * 100

print("전체 비교 영화 수:", len(ground_truth))
print("정확히 추정한 영화 수:", exact_count)
print("오차가 발생한 영화 수:", len(ground_truth) - exact_count)
print(f"정확 일치율: {accuracy:.4f}%")
print(f"평균 절대 오차(MAE): {mae:.4f}")
print(f"평균 상대 오차(MRE): {mre:.4f}%")
print("최대 절대 오차:", max(absolute_errors))