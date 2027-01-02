# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        #initialize
        res = []
        q = deque([root])

        #base case
        if not root:
            return []
        
        while q:
            #snapshot
            level_len = len(q)
            level = []
            #process nodes in level
            for i in range(level_len):
                # pop curr node
                node = q.popleft()
                # process it
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                #once node is processed add it to level
                level.append(node.val)
            # add the last node in the level to res for that level
            res.append(level[-1])
        return res
        

            


        