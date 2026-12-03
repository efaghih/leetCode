class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        
        
        if len(nums) < 2:
            if val in nums:
                return 0
            else :
                return 1
        
        
        l = 0
        r = len(nums) - 1
        k2 = 0
        
        
        
        
        
        while l <= r:
            if nums[r] != val:
                if nums[l] == val:
                       nums[l] = nums[r]
                       r -= 1
                       k2+= 1
                
                l += 1
                    
            else:
                k2 += 1
                r -= 1
                
        print(nums, k2)
           
        return len(nums) - k2