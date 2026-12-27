from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        
        def bfs():
            v = set()
            level = 0

            while q:
                for x in range(len(q)):
                    r, c = q.popleft()
                    grid[r][c] = min(grid[r][c], level)

                    neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
                    for dr, dc in neighbors:
                        if (min(r+dr, c+dc) < 0 or r+dr == ROWS or c+dc == COLS 
                        or grid[r+dr][c+dc] == -1 or grid[r+dr][c+dc] == 0 
                        or (r+dr, c+dc) in v):
                            continue
                        else:
                            q.append((r+dr, c+dc))
                            v.add((r+dr, c+dc))
                level += 1
                
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append((i, j))

        bfs()
        