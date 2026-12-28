class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        max_heap = []
        for count, char in [(-a, "a"), (-b, "b"), (-c, "c")]:
            if count != 0:
                heapq.heappush(max_heap, (count, char))
        res = []
        while max_heap:
            count, ch = heapq.heappop(max_heap)
            if len(res) >= 2 and res[-1] == res[-2] == ch:
                # skip this one
                if not max_heap:
                    print("break")
                    break
                second_count, second_ch = heapq.heappop(max_heap)
                res.append(second_ch)
                if second_count + 1 < 0:
                    heapq.heappush(max_heap, (second_count + 1, second_ch))
                heapq.heappush(max_heap, (count, ch))
            else:
                res.append(ch)
                if count + 1 < 0:
                    heapq.heappush(max_heap, (count + 1, ch))
        
        return "".join(res)
