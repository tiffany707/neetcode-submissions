class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)

        adj = collections.defaultdict(list)

        for f, t in tickets:
            adj[f].append(t)

        res = []
        # visited = collections.defaultdict(set())

        def rec(f):
            while adj[f]:
                o = adj[f].pop()
                rec(o)
            
            res.append(f)

        rec("JFK")
        return res[::-1]
