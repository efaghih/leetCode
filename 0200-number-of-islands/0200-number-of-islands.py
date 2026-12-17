class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        rows = len(grid)
        cols = len(grid[0])

        visited = set()
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        stk = []

        cnt = 0

        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visited and grid[r][c] != '0':    
                    visited.add((r,c))
                    stk.append((r,c))

                    while stk:
                        cr, cc = stk.pop()

                        for dr, dc in directions:
                            nr, nc = cr + dr, cc + dc

                            if 0<= nr < rows and 0<= nc < cols and (nr,nc) not in visited:
                            
                                if grid[nr][nc] == '1':
                                    visited.add((nr,nc))
                                    stk.append((nr,nc))

                    cnt += 1

        return cnt

