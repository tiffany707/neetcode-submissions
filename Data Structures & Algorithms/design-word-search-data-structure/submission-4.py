class WordDictionary:

    def __init__(self):
        self.children = {}
        self.isEnd = False

    def addWord(self, word: str) -> None:
        head = self
        for w in word:
            if not w in head.children:
                head.children[w] = WordDictionary()
            head = head.children[w]
        head.isEnd = True

    def search(self, word: str) -> bool:
        return self.rec(self, word)
    
    def rec(self, c, word):
        # print(c)
        head = c
        for i in range(len(word)):
            if word[i] == ".":
                ans = False
                for c in head.children.values():
                    ans = ans or self.rec(c, word[i+1:])
                return ans
            if word[i] not in head.children:
                return False
            head = head.children[word[i]]
        return head.isEnd
