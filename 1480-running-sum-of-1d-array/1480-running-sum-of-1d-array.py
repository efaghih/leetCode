class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        
        cnt = 0
        
        for i in range(len(nums)):
            cnt += nums[i]
            nums[i] = cnt
        return nums