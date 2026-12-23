# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def traverse(root, mx):

            if root is None:
                return 0
            
            if root.val >= mx:
                return 1 + traverse(root.left, root.val) + traverse(root.right, root.val)
            else:
                return traverse(root.left, mx) + traverse(root.right, mx)

        return traverse(root, root.val)
            
            

        

        