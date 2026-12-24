class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        aL = collections.defaultdict(list)

        for word in wordList:
            for c in range(len(word)):
                pattern = word[:c] + "*" + word [c+1:]
                aL[pattern].append(word)

        q = collections.deque()
        q.append(beginWord)

        res = 0
        visited = set()

        while q:
            res += 1
            length = len(q)
            for i in range(length):
                word = q.popleft()
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j+1:]
                    for p in aL[pattern]:
                        if p not in visited:
                            if p == endWord:
                                return res + 1
                            visited.add(p)
                            q.append(p)

        return 0
            