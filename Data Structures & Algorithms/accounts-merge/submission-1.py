from collections import defaultdict
from typing import List

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        id_to_name = {}
        email_to_id = {}
        graph = defaultdict(list)
        for i, (name, *emails) in enumerate(accounts):
            id_to_name[i] = name
            for e in emails:
                if e in email_to_id:
                    acc = email_to_id[e]
                    graph[acc].append(i)
                    graph[i].append(acc)
                else:
                    email_to_id[e] = i
        
        def dfs(acc):
            if acc in visited:
                return []
            
            visited.add(acc)
            mails = accounts[acc][1:]
            for nei in graph[acc]:
                if nei not in visited:
                    mails.extend(dfs(nei))
            
            return mails
        

        visited = set()
        res = []
        for acc, name in id_to_name.items():
            if acc not in visited:
                emails = sorted(list(set(dfs(acc))))
                res.append([name] + emails)
        
        return res

            
            