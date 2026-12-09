# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        result = []
        def dfs(node, max_p):
            if not node:
                return
            
            # middle, left, right
            if max_p <= node.val:
                max_p = node.val
                result.append(node.val)
            
            dfs(node.left, max_p)
            dfs(node.right, max_p)

        dfs(root, root.val)
        return len(result)

        