# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        #initialize queue
        q = deque([root])
        #while queue is not empty
        while q:
            #snapshot
            level_len = len(q)
            level = []
            #for q in current level
            for i in range(level_len):
                #visit current node
                cur = q.popleft()
                #for children: add to queue
                if cur.left: q.append(cur.left)
                if cur.right: q.append(cur.right)
                    #append to curr level
                level.append(cur.val)
            res.append(level)
        return res

            
            
        


