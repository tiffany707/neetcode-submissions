class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS = len(board)
        COLS = len(board[0])

        def rec(i, j):
            # print(i,j)
            if i < 0 or j < 0 or i >= ROWS or j >= COLS or board[i][j] != "O":
                return 

            board[i][j] = "T"
            rec(i + 1, j)
            rec(i - 1, j)
            rec(i, j + 1)
            rec(i, j - 1) 
            

        

        for i in range(ROWS):
            rec(i, 0)
            rec(i, COLS-1)
        
        for i in range(COLS):
            rec(0, i)
            rec(ROWS - 1, i)
        # print(board)
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == "O":
                    board[i][j] = "X"
                if board[i][j] == "T":
                    board[i][j] = "O"