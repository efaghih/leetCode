
import heapq
        
class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        # max_w = 0
        # for cstm in accounts:
        #     curr_w = sum(cstm)
        #     if (curr_w > max_w):
        #         max_w = curr_w
        
        # return max_w


        
        # Pythonic
        #return max(map(sum, accounts))

        hp = []

        for i, banks in enumerate(accounts):
            heapq.heappush(hp, -1*sum(accounts[i]))

        return -1 * heapq.heappop(hp)
