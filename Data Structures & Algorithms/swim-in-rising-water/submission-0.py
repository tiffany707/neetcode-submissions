import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        h = []
        visited = set()

        h.append([grid[0][0], [0,0]])
        node = [grid[0][0], [0,0]]

        while h and node[1] != [len(grid) - 1, len(grid[0]) - 1]:
            node = heapq.heappop(h)
            if tuple(node[1]) in visited:
                continue
            # print(node)
            visited.add(tuple(node[1]))
            i = node[1][0]
            j = node[1][1]

            if i + 1 < len(grid):
                heapq.heappush(h, [max(grid[i + 1][j], node[0]), [i + 1, j]])
            if j + 1< len(grid[0]):
                heapq.heappush(h, [max(grid[i][j + 1], node[0]), [i, j + 1]])
            if i > 0: 
                heapq.heappush(h, [max(grid[i - 1][j], node[0]), [i - 1, j]])
            if j  > 0:
                heapq.heappush(h, [max(grid[i][j - 1], node[0]), [i, j - 1]])

        return node[0]

        