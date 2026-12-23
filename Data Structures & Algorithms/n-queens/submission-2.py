class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for _ in range(n)] for _ in range(n)]
        # print(board)

        res = []
        cols = set()
        pdiag = set()
        ndiag = set()

        def rec(i):
            # print(board)
            if i >= n:
                path = []
                for row in board:
                    path.append("".join(row))
                res.append(path)
                return 
                
            for x in range(n):
                if x in cols or i-x in ndiag or i+x in pdiag:
                    continue
                cols.add(x)
                ndiag.add(i-x)
                pdiag.add(i+x)
                board[i][x] = "Q"
                rec(i + 1)
                board[i][x] = "."
                cols.remove(x)
                ndiag.remove(i-x)
                pdiag.remove(i+x)

                    
        rec(0)

        return res