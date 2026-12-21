# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def _depth(node: TreeNode | None) -> int:
            if not node: return 0

            lheight = _depth(node.left)
            rheight = _depth(node.right)

            return max(lheight, rheight) + 1

        return _depth(root)