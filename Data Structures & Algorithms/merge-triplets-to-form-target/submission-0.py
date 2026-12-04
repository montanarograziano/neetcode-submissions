class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        k = [1, 1, 1]
        for a, b, c in triplets:
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            
            if a == target[0]:
                k[0] = max(0, k[0] - 1)
            if b == target[1]:
                k[1] = max(0, k[1] - 1)
            if c == target[2]:
                k[2] = max(0, k[2] - 1)
        

        return k == [0, 0, 0]