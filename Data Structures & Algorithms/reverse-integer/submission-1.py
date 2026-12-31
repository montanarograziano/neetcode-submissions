class Solution:
    def reverse(self, x: int) -> int:
        MIN = -(2**31)
        MAX = (2**31) - 1
        res = 0
        sign = 1 if x > 0 else -1
        num = abs(x)
        while num:
            digit = num % 10
            num = int(num / 10)
            res = (res * 10) + digit
        
        res *= sign
        if MIN <= res <= MAX:
            return res
        return 0