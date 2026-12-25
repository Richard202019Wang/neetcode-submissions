class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def backtrack(i, j, path):   
            if i < 0 or j < 0 or i >= len(board) or j >= len(board[0]) or board[i][j] != word[len(path)]:
                return False
            temp = board[i][j]
            new_path = path + temp
            if new_path == word:
                return True
            board[i][j] = '#'

            for (row, col) in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                if backtrack(i + row, j + col, new_path):
                    return True
            board[i][j] = temp

            return False
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if backtrack(i, j, ""):
                    return True
        
        return False