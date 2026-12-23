["A","B","C","E"]
["S","F","C","S"]
["A","D","E","E"]


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def rec(i, j, x,):
            # print(i,j,x, board)
            if x >= len(word):
                return True
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return False
            
            if board[i][j] != word[x]:
                return False
            
            temp = board[i][j]
            board[i][j] = "0"
            ans =  rec(i+1, j, x+1) or rec(i - 1, j, x+1) or  rec(i, j+ 1, x+1) or  rec(i, j - 1, x+1) 
            board[i][j] = temp
            return ans
            


        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0]:
                    if rec(i, j, 0):
                        return True
        return False
        