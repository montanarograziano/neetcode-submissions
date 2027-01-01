class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        
        degree = [0] * n
        graph = defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        for i in range(n):
            degree[i] = len(graph[i])
        leaves = deque([i for i in range(n) if degree[i] == 1])
        while leaves:
            if n <= 2:
                return list(leaves)
            for _ in range(len(leaves)):
                node = leaves.popleft()
                n -= 1
                for nei in graph[node]:
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        leaves.append(nei)


