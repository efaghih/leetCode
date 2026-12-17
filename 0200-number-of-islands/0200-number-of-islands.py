class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        



        rows = len(grid)
        cols = len(grid[0])

        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        stk = []
        cnt = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':    
                    grid[r][c] = 'd'
                    stk.append((r,c))

                    while stk:
                        cr, cc = stk.pop()

                        for dr, dc in directions:
                            nr, nc = cr + dr, cc + dc

                            if 0<= nr < rows and 0<= nc < cols and grid[nr][nc] != 'd':
                            
                                if grid[nr][nc] == '1':
                                    grid[nr][nc] = 'd'
                                    stk.append((nr,nc))

                    cnt += 1

        return cnt

