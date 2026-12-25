class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        res, stack = [], []
        for i in range(len(heights) -1, -1, -1):
            h = heights[i]
            count = 0
            while stack and stack[-1] < h:
                count += 1
                stack.pop()
            
            if len(stack) > 0:
                count += 1
            
            stack.append(h)
            res.append(count)
        
        return res[::-1]