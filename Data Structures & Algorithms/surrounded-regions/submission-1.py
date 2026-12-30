class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        v = set()
        
        def dfs(r, c):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or (r, c) in v or board[r][c] == 'X'):
                return

            v.add((r, c))

            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        for i in range(COLS):
            if board[0][i] == 'O':
                dfs(0, i)
            if board[ROWS-1][i] == 'O':
                dfs(ROWS-1, i)

        for j in range(ROWS):
            if board[j][0] == 'O':
                dfs(j, 0)
            if board[j][COLS-1] == 'O':
                dfs(j, COLS-1)

        for a in range(ROWS):
            for b in range(COLS):
                if board[a][b] == 'O' and (a, b) not in v:
                    board[a][b] = 'X'


        

        


