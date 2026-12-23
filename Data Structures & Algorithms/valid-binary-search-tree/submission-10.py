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

            if root and root.val >= mx:
                return False
            if root and root.val <= mn:
                return False
            
            if dfs(root.left, root.val, mn) is False or dfs(root.right, mx, root.val) is False:
                return False
            else:
                return True
        
        return dfs(root, float('inf'), float('-inf'))
            
            
            
        