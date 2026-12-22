# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        def _inorder(root: TreeNode | None, seq: list[int]):
            if not root: return
            if len(seq) == k: return

            _inorder(root.left, seq)
            seq.append(root.val)
            _inorder(root.right, seq)

        seq = []
        _inorder(root, seq) 
        return seq[k-1]