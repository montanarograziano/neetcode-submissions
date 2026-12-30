class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        heap = [(0, 0)] # cost, point
        res = 0
        visited = set()
        adj = {i: [] for i in range(n)}
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                adj[i].append((dist, j))
                adj[j].append((dist, i))

        while len(visited) < n:
            cost, point = heapq.heappop(heap)
            if point in visited:
                continue
            visited.add(point)
            res += cost
            for cost2, nei in adj[point]:
                if nei not in visited:
                    heapq.heappush(heap, (cost2, nei))
        
        return res




