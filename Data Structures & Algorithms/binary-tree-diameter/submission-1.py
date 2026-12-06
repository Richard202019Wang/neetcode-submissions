# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        result = 0
        def dfs(node, d):
            nonlocal result
            if not node:
                return d
            
            l = dfs(node.left, d)
            r = dfs(node.right, d)

            result = max(result, l + r)

            return 1 + max(l, r)
        dfs(root, 0)
        return result
            
        