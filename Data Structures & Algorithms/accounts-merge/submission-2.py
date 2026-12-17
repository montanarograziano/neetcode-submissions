class UF:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
    
    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x
    
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if rb > ra:
            ra, rb = rb, ra
        
        self.parent[rb] = ra
        return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UF(len(accounts))
        email_to_acc = {} # email -> acc
        for i, (name, *emails) in enumerate(accounts):
            for e in emails:
                if e in email_to_acc:
                    uf.union(i, email_to_acc[e])
                else:
                    email_to_acc[e] = i
        
        emailGroup = defaultdict(list) # acc -> mails
        for e, i in email_to_acc.items():
            emailGroup[uf.find(i)].append(e)
        
        res = []
        for i, emails in emailGroup.items():
            name = accounts[i][0]
            mails = sorted(emails)
            res.append([name] + mails)
        
        return res
