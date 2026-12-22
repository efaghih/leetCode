class Solution:
    def removeOnes(self, grid: list[list[int]]) -> bool:
        pattern = grid[0]
        inverse_pattern = [1 - x for x in grid[0]]

        for line in grid:
            if line != pattern and line != inverse_pattern:
                return False
        
        return True