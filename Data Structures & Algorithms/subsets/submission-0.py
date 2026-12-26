class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            # left path you take the current i to path
            dfs(i + 1)
            # right you dont take it
            subset.pop()
            dfs(i+1)
        
        dfs(0)
        return res
            
        