# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        tbl = {v: i for i, v in enumerate(inorder)}
        idx = 0

        def _build(l: int, r: int) -> TreeNode | None:
            nonlocal idx
            if l > r: return
            rootval = preorder[idx]
            idx += 1

            root = TreeNode(rootval)
            mid = tbl[rootval]
            root.left, root.right = _build(l, mid - 1), _build(mid + 1, r)
            return root

        return _build(0, len(inorder) - 1)
        