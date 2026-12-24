class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        i = 0
        while i < len(num):
            while stack and int(stack[-1]) > int(num[i]) and k > 0:
                stack.pop()
                k -= 1
            stack.append(num[i])
            i += 1

        res = stack[:-k] if k > 0 else stack
        return "".join(res).lstrip("0") or "0"
