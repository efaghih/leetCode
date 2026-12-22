class DetectSquares:

    def __init__(self):
        self.pHash = {}

    def add(self, point: list[int]) -> None:
        key = (point[0], point[1])
        self.pHash[key] = self.pHash.get(key, 0) + 1

    def count(self, point: list[int]) -> int:
        a, b = point
        cnt = 0

        for x, y in self.pHash:

            # Make sure it is a valid diagonal
            if a == x or abs(a - x) != abs(b - y):
                continue

            p1 = self.pHash[(x, y)]
            p2 = self.pHash.get((x, b), 0)
            p3 = self.pHash.get((a, y), 0)

            cnt += p1 * p2 * p3

        return cnt