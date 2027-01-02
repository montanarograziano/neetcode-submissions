class Solution:
    def findOrder(self, n: int, prerequisites: List[List[int]]) -> List[int]:
        ind = [0] * n
        g = defaultdict(list)
        for a,b in prerequisites:
            g[b].append(a)
            ind[a] += 1
        
        q = deque([i for i, f in enumerate(ind) if f == 0])
        res = []
        while q:
            cur = q.popleft()
            res.append(cur)
            for nei in g[cur]:
                ind[nei] -= 1
                if ind[nei] == 0:
                    q.append(nei)
        
        return [] if len(res) != n else res