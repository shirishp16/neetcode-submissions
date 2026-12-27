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
            res = []
            if node in path:
                nonlocal x
                x = False
                return []
            if node in v:
                return []
            
            v.add(node)
            path.add(node)

            for nxt in adjList[node]:
                res = res + dfs(nxt)

            path.remove(node)
            res.append(node)
            return res

        
        for i in range(numCourses):
            if i in adjList:
                res = res + dfs(i)
            else:
                res.append(i)

        if x == False:
            return []
        else:
            res.reverse()
            return res

