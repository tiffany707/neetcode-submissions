class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
    

        x = 0
        
        aL = collections.defaultdict(list)
        for w in words:
                for c in w:
                    aL[c]
                    
        while x + 1< len(words):
            p1 = words[x]
            p2 = words[x + 1]
            length = min(len(p1), len(p2))
            if len(p1) > len(p2) and p1.startswith(p2):
                return ""


            for i in range(length):
                if p1[i] != p2[i]:
                    aL[p1[i]].append(p2[i])
                    break
            
            x+=1
        
        q = collections.deque()
        inD = collections.defaultdict(int)

        for k, v in aL.items():
            if k not in inD:
                inD[k] = 0
            for i in v:
                inD[i] += 1
        for i, n in inD.items():
            if n == 0:
                q.append(i)

        res = []
        # print(aL, inD)
        while q:
            length = len(q)
            
            for i in range(length):
                node = q.popleft()
                res.append(node)
                for neigh in aL[node]:
                    inD[neigh] -= 1
                    if inD[neigh] == 0:
                        q.append(neigh)
        
        # print(len(visited), len(aL))
        return "".join(res) if len(res) == len(aL) else ""
            


            
            
                    
                
