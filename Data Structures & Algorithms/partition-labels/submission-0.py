class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        last_idx = {char: idx for idx, char in enumerate(s)}
        i = 0
        n = len(s)
        while i < n:
            left, right = i, last_idx[s[i]]
            while left < right:
                right = max(right, last_idx[s[left]])
                left += 1
            
            res.append(right - i + 1)
            i = right + 1

        return res