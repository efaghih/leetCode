class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        
        cnt = 0
        trusted = {}
        trustedin = set()
        
        for a, b in trust:
            trusted[b] = trusted.get(b, 0) + 1
            trustedin.add(a)
        print(trusted)
        for i in range(1,n+1):
            if i in trustedin:
                continue
            
            if trusted.get(i, 0) == n - 1:
                return i
        
        return -1

