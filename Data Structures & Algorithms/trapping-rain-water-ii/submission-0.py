import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        rows, cols = len(heightMap), len(heightMap[0])
        if rows < 3 or cols < 3:
            return 0
        
        res = 0
        max_h = -1
        heap = []
        for r in range(rows):
            for c in range(cols):
                if r in [0, rows - 1] or c in [0, cols - 1]:
                    heapq.heappush(heap, (heightMap[r][c], r, c))
                    heightMap[r][c] = -1
        

        while heap:
            h, r, c = heapq.heappop(heap)
            max_h = max(max_h, h)
            res += max_h - h
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                if nr in range(rows) and nc in range(cols) and heightMap[nr][nc] != -1:
                    heapq.heappush(heap, (heightMap[nr][nc], nr, nc))
                    heightMap[nr][nc] = -1
        
        return res