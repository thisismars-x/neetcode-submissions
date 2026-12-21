# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        maxd = 0

        def _depth(node: TreeNode | None) -> int:
            nonlocal maxd
            if not node: return 0

            lheight, rheight = _depth(node.left), _depth(node.right)
            maxd = max(maxd, lheight + rheight)
            return max(lheight, rheight) + 1

        _depth(root)
        return maxd