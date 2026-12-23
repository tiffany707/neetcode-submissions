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


        
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        res = set()
        lookup = Trie()
        for w in words:
            lookup.add(w)
        ROW = len(board)
        COL = len(board[0])

        def rec(i, j, head, path):
            if head.isEnd:
                head.isEnd = False
                res.add("".join(path))

            if i >= ROW or i < 0 or j >= COL or j < 0 or board[i][j] not in head.children:
                return
            
            head = head.children[board[i][j]]
            path += [board[i][j]]
            
            temp = board[i][j]
            board[i][j] = "#"

            rec(i+1, j, head, path)
            rec(i-1, j, head, path)
            rec(i, j+1, head, path)
            rec(i, j-1, head, path)

            board[i][j] = temp
            path.pop()




        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] in lookup.children:
                    rec(i,j, lookup, [])
        
        return list(res)



                    