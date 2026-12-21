# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def _depth(node: TreeNode | None) -> int:
            if not node: return 0
            
            lheight, rheight = _depth(node.left), _depth(node.right)
            if lheight == -1 or rheight == -1: return -1
            if abs(lheight - rheight) > 1: return -1

            return max(lheight, rheight) + 1

        if _depth(root) == -1: return False
        return True