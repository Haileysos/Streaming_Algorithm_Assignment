import hashlib

class CountMinSketch:
    def __init__(self, w, d):
        self.w = w
        self.d = d
        self.table = [[0] * w for _ in range(d)]

    def hash_positions(self, item):
        for i in range(self.d):
            data = f"{i}:{item}".encode()
            hash_value = int(hashlib.sha256(data).hexdigest(), 16)
            yield hash_value % self.w

    def add(self, item):
        for i, position in enumerate(self.hash_positions(item)):
            self.table[i][position] += 1

    def estimate(self, item):
        return min(
            self.table[i][position]
            for i, position in enumerate(self.hash_positions(item))
        )


cms = CountMinSketch(2000, 5)

count = 0

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        cms.add(movie_id)
        count += 1

print("전체 처리 레코드 수:", count)
print("카운터 배열 너비:", cms.w)
print("카운터 배열 깊이:", cms.d)
print("영화 1193의 추정 빈도:", cms.estimate("1193"))