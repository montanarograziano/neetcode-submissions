class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        l1, l2 = len(s), len(t)
        if l1 < l2:
            return 0
        cache = {} # (i, j)
        def dfs(i, j):
            if (i, j) in cache:
                return cache[(i, j)]
            if j == l2:
                return 1
            if i == l1:
                return 0
            
            res = dfs(i + 1, j)

            if s[i] == t[j]:
                res += dfs(i + 1, j + 1)

            cache[(i, j)] = res
            return cache[(i, j)]
        
        return dfs(0, 0)