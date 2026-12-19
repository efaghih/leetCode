class Solution:
    def numberOfWeakCharacters(self, properties: list[list[int]]) -> int:

        properties.sort(key=lambda x: (-x[0], x[1]))

        max_def = 0
        cnt = 0

        for a, d in properties:
            if d < max_def:
                cnt += 1

            max_def = max(max_def, d)

        return cnt