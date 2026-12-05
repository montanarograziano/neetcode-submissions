class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        if len(s1) + len(s2) != len(s3):
            return False

        c1, c2, c3 = Counter(s1), Counter(s2), Counter(s3)
        if (c1 + c2) != c3:
            return False
        
        dp = {}

        def dfs(i, j, k):
            if (i, j) in dp:
                return dp[(i, j)]

            if k == len(s3):
                return True
            
            dp[(i, j)] = False

            if i < len(s1) and k < len(s3) and s1[i] == s3[k]:
                if dfs(i + 1, j, k + 1):
                    dp[(i, j)] = True
            
            if j < len(s2) and k < len(s3) and s2[j] == s3[k]:
                if dfs(i, j + 1, k + 1):
                    dp[(i, j)] = True
            
            return dp[(i, j)]
        
        return dfs(0, 0, 0)

