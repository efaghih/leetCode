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
                    
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                if write != read:
                    nums[write], nums[read] = nums[read], nums[write]
                write += 1

            