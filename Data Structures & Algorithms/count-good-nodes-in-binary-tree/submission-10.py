# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        count = 0

        def _dfs(node: TreeNode | None, maxv: int):
            nonlocal count
            if not node: return

            if node.val >= maxv:
                maxv = node.val
                count += 1

            if node.left: _dfs(node.left, maxv)
            if node.right: _dfs(node.right, maxv)

        _dfs(root, root.val)
        return count