class Solution:
    def canChange(self, start: str, target: str) -> bool:
        if start.count("L") != target.count("L") or start.count('R') != target.count('R'):
            return False
        
        i, j = 0, 0
        n = len(start)

        def can_match(i, j):
            if start[i] != target[j]:
                return False
            
            if start[i] == 'L':
                return i >= j
            else:
                return i <= j


        while i < n and j < n:
            while i < n and start[i] == '_':
                i += 1
            while j < n and target[j] == '_':
                j += 1
            
            if i == n or j == n:
                break

            if not can_match(i, j):
                return False
            
            i, j = i + 1, j + 1
        
        return True