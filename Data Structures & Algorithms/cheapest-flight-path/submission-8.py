class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for a, b, price in flights:
            graph[a].append((b, price))
        
        visited = set() # (flight, steps)
        heap = [(0, src, -1)] # (price, flight, steps)
        while heap:
            price, flight, steps = heapq.heappop(heap)
            if steps > k or (flight, steps) in visited:
                continue
            visited.add((flight, steps))
            if flight == dst:
                return price

            for nei, price2 in graph[flight]:
                heapq.heappush(heap, (price + price2, nei, steps + 1))
        
        return -1
