from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        found = False
        def bfs():
            ROWS, COLS = len(grid), len(grid[0])
            v = set()
            q = deque()
            q.append((0, 0))
            v.add((0, 0))
            length = 0

            while q:
                for i in range(len(q)):
                    r, c = q.popleft()
                    if r == ROWS-1 and c == COLS-1:
                        nonlocal found
                        found = True
                        return length+1
                    
                    neighbors = ([[0, 1], [0, -1], [1, 0], [-1, 0], 
                    [1, 1], [1, -1], [-1, 1], [-1, -1]])
                    for dr, dc in neighbors:
                        if (min(r+dr, c+dc) < 0 or r+dr == ROWS or c+dc == COLS
                        or (r+dr, c+dc) in v or grid[r+dr][c+dc] == 1):
                            continue
                        q.append((r+dr, c+dc))
                        v.add((r+dr, c+dc))
                length += 1
        
        length = bfs()

        if grid[0][0] == 1 or not found:
            return -1 
        else:
            return length
