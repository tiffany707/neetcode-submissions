class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        ROWS = len(grid)
        COLS = len(grid[0])

        def rec(i,j):
            if i < 0 or j < 0 or i >= ROWS or j >= COLS or grid[i][j] == 0:
                return 0
            
            grid[i][j] = 0
            ans = rec(i + 1, j) + rec(i - 1, j) + rec(i, j + 1) + rec(i, j - 1) + 1
            # print(ans)
            return ans


        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    res = max(res, rec(i,j))
        return res