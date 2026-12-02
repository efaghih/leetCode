class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        cnt = 0
        res = []
        for i in range(len(nums)):
            cnt += nums[i]
            res.append(cnt)
        return res