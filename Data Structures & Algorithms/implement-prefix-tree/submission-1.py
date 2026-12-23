class PrefixTree:

    def __init__(self):
        self.children = {}
        self.isEnd = False

    def insert(self, word: str) -> None:
        head = self
        for w in word:
            if w not in head.children:
                head.children[w] = PrefixTree()
            head = head.children[w]
        head.isEnd = True
            

    def search(self, word: str) -> bool:
        head = self
        for w in word:
            if w not in head.children:
                return False
            head = head.children[w]
        return head.isEnd

    def startsWith(self, prefix: str) -> bool:
        head = self
        for w in prefix:
            if w not in head.children:
                return False
            head = head.children[w]
        return True
        
        