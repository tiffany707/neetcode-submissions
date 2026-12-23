from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS = len(grid)
        COLS = len(grid[0])
        visited = set()
        q = deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append([i,j])

        time = 0
        while q:
            length = len(q)

            for i in range(length):
                val = q.popleft()
                v = grid[val[0]][val[1]]
                if v == -1:
                    continue
                elif v != 0:
                    grid[val[0]][val[1]] = time
                i = val[0]
                j = val[1]

                if i > 0 and tuple([i-1,j]) not in visited :
                    visited.add(tuple([i-1,j]))
                    q.append([i - 1, j])
                if j > 0 and tuple([i,j-1]) not in visited:
                    visited.add(tuple([i,j-1]))
                    q.append([i, j - 1])
                if i < ROWS - 1 and tuple([i+1,j]) not in visited:
                    visited.add(tuple([i+1,j]))
                    q.append([i + 1, j])
                if j < COLS - 1 and tuple([i,j+1]) not in visited:
                    visited.add(tuple([i,j+1]))
                    q.append([i, j + 1])
            time += 1

                
                

        

            



        