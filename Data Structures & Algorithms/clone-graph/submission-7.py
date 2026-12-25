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
            
        v = {}

        def dfs(org):
            if org in v:
                return v[org]

            clone = Node(org.val)
            v[org] = clone

            for nxt in org.neighbors:
                clone.neighbors.append(dfs(nxt))

            return clone

        return dfs(node)

        