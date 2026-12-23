class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        atlantic = set()
        pacific = set()
        res =[]
        ROWS = len(heights)
        COLS = len(heights[0])

        
        def rec(i, j, lookup, prev):
            if i < 0 or j < 0 or i >= ROWS or j >= COLS or heights[i][j] == "#" or heights[i][j] < prev or tuple([i,j]) in lookup:
                return

            lookup.add(tuple([i, j]))
            temp = heights[i][j]
            rec(i + 1, j, lookup, temp)
            rec(i - 1, j, lookup, temp)
            rec(i, j + 1, lookup, temp)
            rec(i, j - 1, lookup, temp)

        
        for i in range(ROWS):
            rec(i,0, pacific, -1)
            rec(i, COLS - 1, atlantic, -1)
        
        for i in range(COLS):
            rec(0, i, pacific, -1)
            rec(ROWS - 1, i, atlantic, -1)

        for p in pacific:
            if p in atlantic:
                res.append(list(p))
        # print(heights, atlantic, pacific)
        
        return res



