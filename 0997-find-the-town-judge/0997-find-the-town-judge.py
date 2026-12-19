class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        if n == 1 and not trust:
            return 1

        score = {}
        for a, b in trust:
            score[a] = score.get(a, 0) - 1
            score[b] = score.get(b, 0) + 1

        for person, s in score.items():
            if s == n - 1:
                return person

        return -1