class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        
        rows = len(image)
        cols = len(image[0])

        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        stk = [(sr,sc)]
        visited = {(sr, sc)}
        
        while stk:
            r, c = stk.pop()
            
            
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (0 <= nr < rows) and (0 <= nc < cols) and image[nr][nc] == image[r][c]:
                    if (nr, nc) not in visited:
                        visited.add((nr, nc))
                        stk.append((nr, nc))
            image[r][c] = color


        return image    