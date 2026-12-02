class Solution:
    def jump(self, nums: List[int]) -> int:
        dp = {}
        def dfs(i):
            if i in dp:
                return dp[i]
            if i == len(nums) - 1:
                return 0
            
            if nums[i] == 0:
                return float("inf")
            
            res = float("inf")
            for j in range(i + 1, min(len(nums), i + nums[i] + 1)):
                res = min(res, 1 + dfs(j))

            dp[i] = res
            return dp[i]
        
        return dfs(0)
            
            