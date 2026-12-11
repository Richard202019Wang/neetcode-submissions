# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx_map = {val : idx for idx ,val in enumerate(inorder)}
        self.pre_idx = 0
        def dfs(l, r):
            if l > r:
                return None
            root = preorder[self.pre_idx]
            self.pre_idx += 1
            root_node = TreeNode(root)
            
            mid_val = idx_map[root]

            root_node.left = dfs(l, mid_val - 1)
            root_node.right = dfs(mid_val + 1, r)

            return root_node
        
        return dfs(0, len(inorder) - 1)
        
        
        