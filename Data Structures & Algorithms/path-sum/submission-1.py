# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        pathSum = 0

        def dfs(root, pathSum):
            if root is None:
                return False
            
            pathSum += root.val
            if root.left is None and root.right is None:
                if pathSum == targetSum:
                    return True
                else:
                    return False
            
            return dfs(root.left, pathSum) or dfs(root.right, pathSum)

        return dfs(root, pathSum)


            
