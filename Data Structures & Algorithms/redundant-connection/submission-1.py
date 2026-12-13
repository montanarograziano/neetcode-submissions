class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = [i for i in range(n + 1)]
        def find(a):
            while a != parent[a]:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return [a, b]

            parent[ra] = rb
        
        for a,b in edges:
            res = union(a, b)
            if res is not None:
                return res

