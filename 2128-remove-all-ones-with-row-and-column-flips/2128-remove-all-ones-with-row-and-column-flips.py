class Solution:
    def removeOnes(self, grid: list[list[int]]) -> bool:
        rows , cols = len(grid) , len(grid[0])
        op_grid_zr = []

        for c in range(cols):
            op_grid_zr.append(grid[0][c] ^1)     

        for r in range(rows):
            if grid[0] != grid[r] and op_grid_zr != grid[r]:
                return False
        return True
            
        