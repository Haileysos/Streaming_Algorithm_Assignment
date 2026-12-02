ground_truth = set()

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"
        ground_truth.add(item)

print("전체 고유 원소 수:", len(ground_truth))
print("1::1193 포함 여부:", "1::1193" in ground_truth)
print("99999::99999 포함 여부:", "99999::99999" in ground_truth)