class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        v = set()
        path = set()
        adjList = {}
        res = []
        possible = True

        for nxt, src in prerequisites:
            if nxt not in adjList:
                adjList[nxt] = []
            if src not in adjList:
                adjList[src] = []
            adjList[src].append(nxt)

        def dfs(n, p):
            nonlocal possible
            if n in v:
                if n in p:
                    possible = False
                return

            v.add(n)
            p.add(n)

            for nxt in adjList[n]:
                dfs(nxt, p)
            
            p.remove(n)
            res.append(n)
            
            return
            

        for node in range(numCourses):
            if node in adjList:
                dfs(node, path)
            else:
                res.append(node)

        if possible is False:
            return []
        else:
            res.reverse()
            return res




