from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        total = 0
        q = deque()
        minutes = 0
        rotten = 0

        def bfs(minutes, rotten):

            while q:
                for i in range(len(q)):
                    r, c = q.popleft()

                    neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
                    for dr, dc in neighbors:
                        if (min(r+dr, c+dc) < 0 or r+dr == ROWS or c+dc == COLS
                        or grid[r+dr][c+dc] != 1):
                            continue
                        q.append((r+dr, c+dc))
                        grid[r+dr][c+dc] = 2
                        rotten += 1
                
                minutes += 1
            
            return (minutes-1, rotten)


        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] != 0:
                    total += 1
                    if grid[i][j] == 2:
                        q.append((i, j))
                        rotten += 1
        
        if total == 0:
            return 0
        
        minutes, rotten = bfs(minutes, rotten)

        if rotten != total:
            return -1
        else:
            return minutes
        





        