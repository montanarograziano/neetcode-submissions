class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph = defaultdict(list)
        for a,b in prerequisites:
            graph[a].append(b)
        
        def dfs(node, dst, visited):
            if node in visited:
                return False
            
            visited.add(node)
            if node == dst:
                return True
            
            res = False
            for nei in graph[node]:
                res |= dfs(nei, dst, visited)
            
            return res
        

        res = [False] * len(queries)
        for i, (a,b) in enumerate(queries):
            res[i] = dfs(a, b, set())
        
        return res

            