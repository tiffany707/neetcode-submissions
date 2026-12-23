class Trie:
    def __init__(self):
        self.children = {}
        self.isEnd = False
    
    def add(self, word):
        head = self
        for w in word:
            if w not in head.children:
                head.children[w] = Trie()
            head = head.children[w]
        head.isEnd = True
 
    
    def search(self, i, j, head, path, res, board):
        # print(path)
        board[i][j] = "#"
        if head.isEnd:
            head.isEnd = False
            res.append("".join(path))


        if i + 1 <len(board) and board[i + 1][j] in head.children and board[i + 1][j] != "#":
            temp = board[i + 1][j]
            self.search(i+1, j, head.children[board[i+1][j]], path + [board[i+1][j]], res, board)
            board[i + 1][j] = temp

        if i - 1 >= 0 and board[i - 1][j] in head.children and board[i - 1][j] != "#":
            temp = board[i - 1][j]
            self.search(i-1, j, head.children[board[i-1][j]], path + [board[i-1][j]], res, board)
            board[i - 1][j] = temp


        if j + 1 <len(board[0]) and board[i][j + 1] in head.children and board[i][j+1] != "#":
            temp = board[i][j+1]
            self.search(i, j+1, head.children[board[i][j+1]], path + [board[i][j+1]], res, board)
            board[i][j+1] = temp

        if j - 1 >= 0 and board[i][j-1] in head.children and board[i][j-1] != "#":
            temp = board[i][j-1]
            self.search(i, j-1, head.children[board[i][j-1]], path + [board[i][j-1]], res, board)
            board[i][j-1] = temp


        
        

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = []
        path = []
        lookup = Trie()
        for w in words:
            lookup.add(w)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] in lookup.children:
                    temp = board[i][j]
                    lookup.search(i, j, lookup.children[board[i][j]], [board[i][j]], res, board )
                    board[i][j] = temp
        
        return res



                    