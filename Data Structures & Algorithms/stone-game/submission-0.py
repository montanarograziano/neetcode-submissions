class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        dp = {}
        def dfs(l, r):
            if (l, r) in dp:
                return dp[(l, r)]
            
            if l > r:
                return 0
            
            alice_turn = (r - l + 1) % 2 == 0
            left = piles[l] if alice_turn else 0
            right = piles[r] if alice_turn else 0
            dp[(l, r)] = max(left + dfs(l + 1, r), right + dfs(l, r - 1))
            return dp[(l, r)]



        total = sum(piles)
        alice_score = dfs(0, len(piles) - 1)
        return alice_score > (total - alice_score)