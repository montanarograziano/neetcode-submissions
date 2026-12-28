class Solution:
    def numSquares(self, n: int) -> int:
        cache = {0: 0}
        def dfs(target):
            if target in cache:
                return cache[target]
            
            res = target
            for i in range(1, target + 1):
                if i * i > target:
                    break
                res = min(res, 1 + dfs(target - i * i))
            cache[target] = res
            return res
        
        return dfs(n)