class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i: int, can_buy: bool) -> int:
            if i >= len(prices):
                return 0
            if (i, can_buy) in memo:
                return memo[(i, can_buy)]

            best = dfs(i + 1, can_buy)

            if can_buy:
                best = max(best, -prices[i] + dfs(i + 1, False))
            else:
                best = max(best, prices[i] + dfs(i + 2, True))

            memo[(i, can_buy)] = best
            return best

        return dfs(0, True)