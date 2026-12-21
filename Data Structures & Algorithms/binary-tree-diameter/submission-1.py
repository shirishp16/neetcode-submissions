# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def traverse(root):

            if root is None:
                return 0

            lh = traverse(root.left)
            rh = traverse(root.right)

            nonlocal res
            res = max(res, (lh + rh))

            return max(lh + 1, rh + 1)
        
        traverse(root)
        return res

        