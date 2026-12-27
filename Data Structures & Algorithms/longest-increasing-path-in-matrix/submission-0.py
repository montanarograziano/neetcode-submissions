class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        cache = {} # r, c
        rows, cols = len(matrix), len(matrix[0])
        def dfs(r, c):
            if (r, c) in cache:
                return cache[(r, c)]
            

            best = 1
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    best = max(best, 1 + dfs(nr, nc))
            
            cache[(r, c)] = best
            return cache[(r, c)]
        
        res = 1
        for r in range(rows):
            for c in range(cols):
                res = max(res, dfs(r, c))
        
        return res