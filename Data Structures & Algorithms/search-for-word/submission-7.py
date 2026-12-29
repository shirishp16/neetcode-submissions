class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c, char, p):
            if (min(r, c) < 0 or r == ROWS or c == COLS 
            or board[r][c] != word[char] or (r, c) in p):
                return False

            if char == len(word) - 1:
                return True

            p.add((r, c))

            found = dfs(r+1, c, char+1, p) or dfs(r-1, c, char+1, p) or dfs(r, c+1, char+1, p) or dfs(r, c-1, char+1, p)

            p.remove((r, c))
            return found


        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0, set()):
                        return True

        return False