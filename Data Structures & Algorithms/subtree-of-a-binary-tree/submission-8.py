# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot: return True
        if not root: return False
        
        def _is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
            if not p and not q: return True
            if (not p and q) or (not q and p): return False
            return p.val == q.val and _is_same_tree(p.left, q.left) and _is_same_tree(p.right, q.right)

        stack = [root]

        while stack:
            node = stack.pop()
            if node.val == subRoot.val:
                if _is_same_tree(node, subRoot):
                    return True

            if node.left: stack.append(node.left)
            if node.right: stack.append(node.right)

        return False