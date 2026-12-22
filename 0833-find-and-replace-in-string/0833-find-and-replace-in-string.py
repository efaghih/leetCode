class Solution:
    def findReplaceString(self, s: str,
                          indices: list[int],
                          sources: list[str],
                          targets: list[str]) -> str:

        mp = {}

        for i, source, target in zip(indices, sources, targets):
            if s.startswith(source, i):
                mp[i] = (len(source), target)

        res = []
        n = 0

        while n < len(s):
            if n in mp:
                length, target = mp[n]
                res.append(target)
                n += length
            else:
                res.append(s[n])
                n += 1

        return "".join(res)