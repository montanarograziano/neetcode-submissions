class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0
        graph = [[] for _ in range(n)]
        for s, d, p in flights:
            graph[s].append([d, p])
        
        q = deque([(0, src, 0)])
        while q:
            price, node, stops = q.popleft()
            if stops > k:
                continue
            
            for nei, w in graph[node]:
                next_price = w + price
                if next_price < prices[nei]:
                    prices[nei] = next_price
                    q.append((next_price, nei, stops + 1))
        
        return prices[dst] if prices[dst] != float("inf") else -1
