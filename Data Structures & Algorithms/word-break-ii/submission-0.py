class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        memo = {}

        def dfs(i: int) -> list[str]:
            if i == len(s):
                return [""]
            if i in memo:
                return memo[i]

            res = []
            for j in range(i + 1, len(s) + 1):
                word = s[i:j]
                if word in word_set:
                    for suffix in dfs(j):
                        if suffix:
                            res.append(word + " " + suffix)
                        else:
                            res.append(word)

            memo[i] = res
            return res

        return dfs(0)