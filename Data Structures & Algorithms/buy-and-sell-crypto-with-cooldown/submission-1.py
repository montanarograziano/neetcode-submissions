class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def dfs(i, can_buy):
            if (i, can_buy) in dp:
                return dp[(i, can_buy)]

            if i >= len(prices):
                return 0
            
            sec = prices[i] + dfs(i + 2, not can_buy) if not can_buy else - prices[i] + dfs(i + 1, not can_buy)
            dp[(i, can_buy)] = max(dfs(i + 1, can_buy), sec)
            return dp[(i, can_buy)]
        
        return dfs(0, True)
