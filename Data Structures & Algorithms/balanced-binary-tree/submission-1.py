# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, d):
            if not node:
                return (0, True)
            
            l, l_isbalance = dfs(node.left, d + 1)
            r, r_isbalance = dfs(node.right, d + 1)

            if l_isbalance and r_isbalance:
                if abs(l - r) <= 1:
                    
                    return (max(l, r) + 1, True)
            
            return (max(l, r) + 1, False)
        
        return dfs(root, 0)[1]

        