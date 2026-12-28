class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        res = 0
        v = set()

        def dfs(r, c):

            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or (r, c) in v or grid[r][c] == '0'):
                return

            v.add((r, c))

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)



        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in v:
                    dfs(i, j)
                    res += 1

        return res
        