# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        q = deque([root])
        while q:
            cur = q.popleft()
            res.append(str(cur.val) if cur else 'N')
            if cur:
                q.append(cur.left)
                q.append(cur.right)
        
        return ",".join(res)



        
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = iter(data.split(","))
        first = next(vals)
        if first == "N":
            return None

        root = TreeNode(int(first))
        q = deque([root])

        while q:
            cur = q.popleft()
            left_val = next(vals)
            if left_val != "N":
                cur.left = TreeNode(int(left_val))
                q.append(cur.left)

            right_val = next(vals)
            if right_val != "N":
                cur.right = TreeNode(int(right_val))
                q.append(cur.right)

        return root

