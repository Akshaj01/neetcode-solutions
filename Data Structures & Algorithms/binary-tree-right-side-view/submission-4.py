# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        res = []

        if not root:
            return []

        while q:

            q_len = len(q)
            # level = []
            right = None
            for i in range(q_len):
                cur = q.popleft()
                if cur.left: q.append(cur.left)
                if cur.right: q.append(cur.right)
                # level.append(cur.val)
                right = cur.val
            res.append(right)
        
        return res




        