# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(curr: Optional[TreeNode]):
            if not curr:
                return [True, 0]
            
            left = dfs(curr.left)
            right = dfs(curr.right)

            newdepth = 1 + max(left[1], right[1])
            validity = left[0] and right[0] and abs(left[1] - right[1]) <= 1
            return [validity, newdepth]

        res = dfs(root)  
        return res[0]      