class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:

        if len(timePoints) > 1440:
            return 0

        seen = [False] * 1440

        for t in timePoints:
            m = int(t[:2]) * 60 + int(t[3:])

            if seen[m]:
                return 0

            seen[m] = True

        first = prev = -1
        diff = 1440

        for m in range(1440):
            if seen[m]:
                if first == -1:
                    first = m
                else:
                    diff = min(diff, m - prev)

                prev = m

        return min(diff, 1440 - prev + first)
        