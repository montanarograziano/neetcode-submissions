class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        res = []
        j = 0
        for i, ch in enumerate(s):
            if j < len(spaces) and spaces[j] == i:
                res.append(" ")
                j += 1
            res.append(ch)
        return "".join(res)