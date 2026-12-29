class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        capital_heap = []
        profit_heap = []
        for i, cap in enumerate(capital):
            heapq.heappush(capital_heap, (cap, i))
        
        for _ in range(k):
            # can we pop from capital and push to profit?
            while capital_heap and w >= capital_heap[0][0]:
                idx = heapq.heappop(capital_heap)[1]
                new_profit = - profits[idx]
                heapq.heappush(profit_heap, new_profit)
            
            # pop from profit if there's any
            if profit_heap:
                w -= heapq.heappop(profit_heap)
            else:
                break


        return w