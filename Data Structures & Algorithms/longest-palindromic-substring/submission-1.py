class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = [0,-1]
        res_len = 0
        n = len(s)
        for i in range(n):
            # odd palindrom
            l, r = i, i
            cur_len = 0
            while l >= 0 and r < n:
                if s[l] == s[r]:
                    cur_len = r - l + 1
                    l -= 1
                    r += 1
                else:
                    break
            
            if cur_len > res_len:
                res = [l + 1, r - 1]
                res_len = cur_len
            
            # even palindrom
            l, r = i, i + 1
            cur_len = 0
            while l >= 0 and r < n:
                if s[l] == s[r]:
                    cur_len = r - l + 1
                    l -= 1
                    r += 1
                else:
                    break
            
            if cur_len > res_len:
                res = [l + 1, r - 1]
                res_len = cur_len
        
        return s[res[0]:res[1] + 1]

            