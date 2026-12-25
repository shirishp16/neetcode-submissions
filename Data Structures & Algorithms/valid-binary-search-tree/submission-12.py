# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(root, mx, mn):
            if root is None:
                return True
            if root.val >= mx or root.val <= mn:
                return False

            
            if not dfs(root.left, root.val, min(mn, root.val)) or not dfs(root.right, max(root.val, mx), root.val):
                return False
            else:
                return True

            

        return dfs(root, float('inf'), float('-inf'))