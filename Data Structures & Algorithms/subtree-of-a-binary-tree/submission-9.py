# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def sameTree(root, sub):
            if root is None and sub is None:
                return True
            if root is None or sub is None:
                return False
            if root.val == sub.val:
                return sameTree(root.left, sub.left) and sameTree(root.right, sub.right)
            else:
                return False

        if root is None:
            return False
        if root.val == subRoot.val:
            if sameTree(root, subRoot):
                return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)