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

        seen = {}
        v = set()
        

        def dfs(node, new):
            if node.val in v:
                return

            v.add(node.val)
            for nxt in node.neighbors:
                newNxt = None
                if nxt not in seen:
                    newNxt = Node(nxt.val)
                    seen[nxt] = newNxt
                else:
                    newNxt = seen[nxt]
                    
                new.neighbors.append(newNxt)

                dfs(nxt, newNxt)

        

                    
        newNode = Node(node.val)
        seen[node] = newNode
        dfs(node, newNode)

        return newNode

        
        
                