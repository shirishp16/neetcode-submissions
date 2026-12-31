# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = deque()
        if root is None:
            return []

        def bfs(root):
            level = 0

            while q:
                temp = []
                for i in range(len(q)):
                    root = q.popleft()
                    temp.append(root.val)
                    if root.left:
                        q.append(root.left)
                    if root.right:
                        q.append(root.right)

                if level % 2 == 1:
                    temp.reverse()

                res.append(temp)
                level+=1

        q.append(root)
        bfs(root)

        return res

                

                
        