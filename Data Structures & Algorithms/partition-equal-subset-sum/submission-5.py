class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        target = sum(nums) // 2
        dp = {}
        def dfs(i, cur):
            if (i, cur) in dp:
                return dp[(i, cur)]
            
            if i == len(nums):
                return False
            
            if cur == target:
                return True
            
            dp[(i, cur)] = dfs(i + 1, cur) or dfs(i + 1, cur + nums[i])

            return dp[(i, cur)]
        
        return dfs(0, 0)