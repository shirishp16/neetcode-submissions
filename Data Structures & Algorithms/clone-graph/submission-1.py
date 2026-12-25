"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
            
        res = Node(node.val)
        v = {}

        def dfs(org, clone):
            if org in v:
                return
            
            v[org] = clone

            for nxt in org.neighbors:
                if nxt in v:
                    clone.neighbors.append(v[nxt])
                else:
                    new = Node(nxt.val)
                    clone.neighbors.append(new)
                    dfs(nxt, new)


        dfs(node, res)

        return res

        