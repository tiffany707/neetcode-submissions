class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        ROWS = len(grid)
        COLS = len(grid[0])

        def rec(i, j):
            if i < 0 or j < 0 or i >= ROWS or j >= COLS  or grid[i][j] == "0" :
                return

            grid[i][j] = "0"

            rec(i+1, j)
            rec(i-1, j)
            rec(i, j+1)
            rec(i, j-1)
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    rec(i,j)
                    res += 1

        return res

