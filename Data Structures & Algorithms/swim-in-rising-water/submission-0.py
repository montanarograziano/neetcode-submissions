class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        heap = [(grid[0][0], 0, 0)] # height, row, col
        visited = set()
        while heap:
            height, r, c = heapq.heappop(heap)
            if (r, c) in visited:
                continue
            visited.add((r, c))
            if (r, c) == (rows - 1, cols - 1):
                return height
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                if nr in range(rows) and nc in range(cols) and (nr, nc) not in visited:
                    new_height = max(grid[nr][nc], height)
                    heapq.heappush(heap, (new_height, nr, nc))
                
