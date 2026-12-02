class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sumN = [nums[0]]
        for i, n in enumerate (range (0, len(nums)-1)):
            sumN.append(sumN[i] + nums[i+1])

        return sumN