count = 0

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")

        count += 1

        if count <= 5:
            print(user_id, movie_id, rating, timestamp)

print("전체 레코드 수:", count)