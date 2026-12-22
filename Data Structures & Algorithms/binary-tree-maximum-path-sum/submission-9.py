# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        # if you get a positive value always take it
        # if we get negative values we can either take or reject them

        maxs = -float('inf')

        def _dfs(node: TreeNode | None) -> int:
            nonlocal maxs
            if not node: return 0
            lsum, rsum = max(0, _dfs(node.left)), max(0, _dfs(node.right))
            maxs = max(maxs, lsum + rsum + node.val)
            return max(lsum, rsum) + node.val

        _dfs(root)
        return maxs