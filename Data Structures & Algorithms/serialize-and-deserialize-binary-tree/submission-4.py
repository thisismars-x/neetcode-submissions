# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []

        def _preorder(node: TreeNode | None):
            if not node: 
                res.append('X')
                return

            res.append(str(node.val))

            _preorder(node.left)
            _preorder(node.right)

        _preorder(root)
        return ','.join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        tree = iter(data.split(','))

        def _scan():
            nonlocal tree

            node = next(tree)
            if node == 'X': return None

            root = TreeNode(int(node))
            root.left, root.right = _scan(), _scan()
            return root

        return _scan()