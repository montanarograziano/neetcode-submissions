class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        res = [-1] * len(queries)
        heap = []
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))
        i = 0
        n = len(intervals)

        # 1) for each query, push all intervals that start before q
        # 2) pop all intervals that end before
        # 3) if there's something, append to res
        for q, idx in sorted_queries:
            while i < n and intervals[i][0] <= q:
                start, end = intervals[i]
                heapq.heappush(heap, (end - start + 1, end))
                i += 1

            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            
            if heap:
                res[idx] = heap[0][0]
        
        return res
