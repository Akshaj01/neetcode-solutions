# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(curr: Optional[TreeNode], low: float, high: float) -> bool:
            if not curr:
                return True
            
            #process
            if not (low < curr.val < high):
                return False

            #recurse
            l = dfs(curr.left, low, curr.val)
            r = dfs(curr.right, curr.val, high)
            #return
            return l and r 
        
        return dfs(root, float("-inf"), float("inf"))
        


        