class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or grid[r][c] == 0):
                return 0

            grid[r][c] = 0

            return 1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)


        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    area = max(area, dfs(i, j))

        return area



        