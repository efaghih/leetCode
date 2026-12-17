class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        
        origin_color = image[sr][sc]
        if origin_color == color:
            return image

        rows = len(image)
        cols = len(image[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        image[sr][sc] = color
        stk = [(sr, sc)]

        while stk:
            r, c = stk.pop()
            
            
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (0 <= nr < rows) and (0 <= nc < cols) and image[nr][nc] == origin_color:
                    image[nr][nc] = color
                    stk.append((nr, nc))
            


        return image    