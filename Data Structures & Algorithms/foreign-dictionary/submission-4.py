class Solution:
    def foreignDictionary(self, words):
        if not words:
            return ""
        res = ""
        indegree = {c: 0 for w in words for c in w}
        graph = defaultdict(set)
        graph[words[0][0]] = set()
        for i in range(1, len(words)):
            w1, w2 = words[i - 1], words[i]
            l1, l2 = len(w1), len(w2)
            if len(w1) > len(w2) and w1[:len(w2)] == w2: # abc, ab
                return ""
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    if c2 not in graph[c1]:
                        graph[c1].add(c2)
                        indegree[c2] += 1
                    break
        
        visited = set()
        q = deque([c for c, ind in indegree.items() if ind == 0])
        while q:
            c = q.popleft()
            visited.add(c)
            res += c
            for nei in graph[c]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
        return "" if len(indegree) != len(visited) else res

