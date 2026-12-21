# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def traverse(p, q):
            if p is None and q is None:
                return True
            elif p is None or q is None:
                return False
            elif (p.val != q.val):
                return False
            
            if (traverse(p.left, q.left) == False):
                return False
            elif (traverse(p.right, q.right) == False):
                return False
            else:
                return True

        return traverse(p, q)

            


        