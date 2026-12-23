class Solution:
    def reverse(self, x: int) -> int:
        MIN = -(2**31)
        MAX = (2**31) - 1

        sign = -1 if x < 0 else 1
        n = abs(x)
        res = 0

        while n:
            digit = n % 10
            n //= 10
            res = res * 10 + digit

        out = sign * res
        return out if MIN <= out <= MAX else 0