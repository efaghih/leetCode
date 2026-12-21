class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # pos = 0
        # for i in range(len(nums)):
        #     if nums[i] != 0:
        #        nums[pos] = nums[i]
        #        pos += 1 
        # 
        # while pos < len(nums):
        #     nums[pos] = 0
        #     pos += 1
        
        
        
        # l = 0
        # for r in range (1, len(nums)):
            
        #     if nums[l] == 0:
        #         if nums[l] != nums[r]:
        #             nums[l] = nums[r]
                
        #     else:
        #         l += 1
                    
        l = 0
        r = 1
        while r<len(nums) and l < len(nums):
            if nums[l] != 0:
                l += 1
                r += 1
                continue
            if nums[r] == 0:
                r += 1
                continue
            
            nums[l] , nums[r] = nums[r] , nums[l]
            l += 1
            r += 1