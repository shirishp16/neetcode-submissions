class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        v = set()
        path = set()
        adjList = {}
        res = []
        x = True

        for dst, src in prerequisites:
            if src not in adjList:
                adjList[src] = []
            if dst not in adjList:
                adjList[dst] = []
            adjList[src].append(dst)
        

        def dfs(node):
            nonlocal x
            if node in path:
                x = False
                return
            if node in v:
                return
            
            v.add(node)
            path.add(node)

            for nxt in adjList[node]:
                dfs(nxt)

            path.remove(node)
            res.append(node)

        
        for i in range(numCourses):
            if i in adjList:
                dfs(i)
            else:
                res.append(i)

        if x == False:
            return []

        res.reverse()
        return res

