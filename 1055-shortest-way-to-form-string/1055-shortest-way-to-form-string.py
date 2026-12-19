class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        j = 0
        count = 0

        while j < len(target):

            old_j = j

            for i in range(len(source)):

                if j < len(target) and source[i] == target[j]:
                    j += 1

            if j == old_j:
                return -1

            count += 1

        return count