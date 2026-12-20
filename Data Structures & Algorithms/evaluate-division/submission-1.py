class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        for (a,b), w in zip(equations, values):
            graph[a].append((b, w))
            graph[b].append((a, 1/w))
        
        res = []
        def dfs(a, b, visited, w):
            if a == b:
                return w
            
            visited.add(a)
            res = -1
            for nei, w2 in graph[a]:
                if nei not in visited:
                    res = dfs(nei, b, visited, w * w2)
                    if res != -1.0:
                        return res
            
            return res

        for a, b in queries:
            if a not in graph or b not in graph:
                res.append(-1.0)
            else:
                res.append(dfs(a, b, set(), 1.0))
        
        return res
