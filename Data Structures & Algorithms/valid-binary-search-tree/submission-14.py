# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root: return True

        def _is_valid(node: TreeNode | None, l: int, r: int) -> bool:
            if not node: return True
            if not (l < node.val < r): return False

            return _is_valid(node.left, l, node.val) and _is_valid(node.right, node.val, r)

        return _is_valid(root, -float('inf'), +float('inf'))

