class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        res = 0
        visit = set()

        def dfs(grid, r, c, visit):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or (grid[r][c]) == '0' or (r, c) in visit):
                return

            visit.add((r, c))

            dfs(grid, r+1, c, visit)
            dfs(grid, r-1, c, visit)
            dfs(grid, r, c+1, visit)
            dfs(grid, r, c-1, visit)
        

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in visit:
                    res += 1
                    dfs(grid, i, j, visit)

        return res




        

        