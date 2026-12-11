# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# class TreeNode:
#     val: int
#     left: TreeNode
#     right: TreeNode

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(r1: Optional[TreeNode], r2: Optional[TreeNode]) ->bool:
            if not r1 and not r2:
                return True
            if not r1 or not r2 or r1.val != r2.val:
                return False
            
            l = isSameTree(r1.left, r2.left);
            r = isSameTree(r1.right, r2.right);

            return (l and r)


        if not subRoot:
            return True

        if not root:
            return False
        
        
        if isSameTree(root, subRoot):
            return True
        
        l = self.isSubtree(root.left, subRoot)
        r = self.isSubtree(root.right, subRoot)

        return l or r




