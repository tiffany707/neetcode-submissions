from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append([i,j])
        time = -1
        while q:
            length = len(q)
            time += 1
            for i in range(length):
                val = q.popleft()
                i = val[0]
                j = val[1]

                if i > 0 and grid[i- 1][j] == 1:
                    grid[i- 1][j] = 2
                    q.append([i - 1,j])
                if j > 0 and grid[i][j - 1] == 1:
                    grid[i][j - 1] = 2
                    q.append([i,j - 1])
                if i < len(grid) - 1 and grid[i + 1][j] == 1:
                    grid[i + 1][j] = 2
                    q.append([i + 1,j])
                if j < len(grid[0]) - 1 and grid[i][j + 1] == 1:
                    grid[i][j + 1] = 2
                    q.append([i,j + 1])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
        return time if time != -1 else 0
