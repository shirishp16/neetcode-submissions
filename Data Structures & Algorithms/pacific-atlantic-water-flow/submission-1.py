class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()
        res = []


        def dfs(r, c, path, prev):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or (r, c) in path or heights[r][c] < prev):
                return
            
            path.add((r, c))

            dfs(r+1, c, path, heights[r][c])
            dfs(r-1, c, path, heights[r][c])
            dfs(r, c+1, path, heights[r][c])
            dfs(r, c-1, path, heights[r][c])
            




        for i in range(ROWS):
            dfs(i, 0, pacific, 0)
            dfs(i, COLS-1, atlantic, 0)
        
        for j in range(COLS):
            dfs(0, j, pacific, 0)
            dfs(ROWS-1, j, atlantic, 0)

        for r, c in pacific:
            if (r, c) in atlantic:
                res.append([r, c])
        
        return res
        


