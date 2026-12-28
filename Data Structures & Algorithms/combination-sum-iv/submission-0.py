class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        cache = {} # sum
        nums.sort()
        def dfs(cur):
            if cur in cache:
                return cache[cur]
            if cur > target:
                return 0
            if cur == target:
                return 1
            
            cache[cur] = 0
            for n in nums:
                if cur + n > target:
                    break
                cache[cur] += dfs(cur + n)

            return cache[cur]
        
        return dfs(0)
