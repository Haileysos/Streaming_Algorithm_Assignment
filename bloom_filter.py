import hashlib

class BloomFilter:
    def __init__(self, m, k):
        self.m = m
        self.k = k
        self.bit_array = bytearray((m + 7) // 8)

    def hash_positions(self, item):
        for i in range(self.k):
            data = f"{i}:{item}".encode()
            hash_value = int(hashlib.sha256(data).hexdigest(), 16)
            yield hash_value % self.m

    def add(self, item):
        for position in self.hash_positions(item):
            self.bit_array[position // 8] |= 1 << (position % 8)

    def contains(self, item):
        for position in self.hash_positions(item):
            if not (self.bit_array[position // 8] & (1 << (position % 8))):
                return False
        return True


bloom = BloomFilter(10000000, 7)

count = 0

with open("ratings.dat", "r", encoding="utf-8") as file:
    for line in file:
        user_id, movie_id, rating, timestamp = line.strip().split("::")
        item = f"{user_id}::{movie_id}"
        bloom.add(item)
        count += 1

print("전체 처리 레코드 수:", count)
print("비트 배열 크기:", bloom.m)
print("해시 함수 개수:", bloom.k)
print("1::1193 포함 여부:", bloom.contains("1::1193"))