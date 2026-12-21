class Solution:
    def wordCount(self, startWords: list[str],
                  targetWords: list[str]) -> int:

        def get_mask(word):
            mask = 0

            for ch in word:
                mask |= 1 << (ord(ch) - ord('a'))

            return mask

        seen = {get_mask(w) for w in startWords}

        cnt = 0

        for w in targetWords:
            mask = get_mask(w)

            for ch in w:
                bit = 1 << (ord(ch) - ord('a'))

                if (mask ^ bit) in seen:
                    cnt += 1
                    break

        return cnt