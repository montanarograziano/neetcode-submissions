class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        n = len(path)
        i = 0

        while i < n:
            # Skip any number of slashes
            while i < n and path[i] == "/":
                i += 1

            # Slice out the folder/command token
            start = i
            while i < n and path[i] != "/":
                i += 1

            token = path[start:i]
            if token == "..":
                if stack:
                    stack.pop()
            elif token and token != ".":
                stack.append(token)

        return "/" + "/".join(stack)