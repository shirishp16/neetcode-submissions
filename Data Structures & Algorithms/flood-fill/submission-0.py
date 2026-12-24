class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        ROWS, COLS = len(image), len(image[0])
        start = image[sr][sc]

        def dfs(image, r, c):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or image[r][c] == color or image[r][c] != start):
                return

            image[r][c] = color

            dfs(image, r+1, c)
            dfs(image, r-1, c)
            dfs(image, r, c-1)
            dfs(image, r, c+1)

            return
        
        dfs(image, sr, sc)
        return image
            






        