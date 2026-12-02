ground_truth = {}

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        ground_truth[movie_id] = ground_truth.get(movie_id, 0) + 1

print("전체 고유 영화 수:", len(ground_truth))
print("전체 평점 등록 횟수:", sum(ground_truth.values()))
print("영화 1193의 실제 빈도:", ground_truth.get("1193", 0))