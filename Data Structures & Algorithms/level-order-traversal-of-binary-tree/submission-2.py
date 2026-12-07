# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        result = []
        d = 0
        q = deque([(root, d)])
        cur = []
        while q:
            node, depth = q.popleft()

            if depth == d:
                cur.append(node.val)
            else:
                result.append(cur)
                d += 1
                cur = [node.val]
            if node.left:
                q.append((node.left, depth + 1))
            if node.right:
                q.append((node.right, depth + 1))
        result.append(cur)
            
        return result
        