from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        res = []

        def dfs(r, c, mx, v):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or heights[r][c] < mx or (r, c) in v):
                return
            
            v.add((r, c))
            curr = heights[r][c]
            
            dfs(r+1, c, curr, v)
            dfs(r-1, c, curr, v)
            dfs(r, c+1, curr, v)
            dfs(r, c-1, curr, v)

        for i in range(ROWS):
            if ((i, 0)) not in pacific:
                dfs(i, 0, heights[i][0], pacific)
        
        for j in range(COLS):
            if ((0, j)) not in pacific:
                dfs(0, j, heights[0][j], pacific)

        for a in range(ROWS):
            if ((a, COLS-1)) not in atlantic:
                dfs(a, COLS-1, heights[a][COLS-1], atlantic)

        for b in range(COLS):
            if ((ROWS-1, b)) not in atlantic:
                dfs(ROWS-1, b, heights[ROWS-1][b], atlantic)

        for r, c in pacific:
            if (r, c) in atlantic:
                res.append([r, c])

        return res










        