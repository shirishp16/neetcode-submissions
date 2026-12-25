class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {}
        v = set()
        path = set()

        for dst, src in prerequisites:
            if dst not in adjList:
                adjList[dst] = []
            if src not in adjList:
                adjList[src] =[]
            adjList[src].append(dst)

        def dfs(course):
            if course in path:
                return False
            if course not in adjList:
                return True
            if course in v:
                return True

            path.add(course)
            v.add(course)

            for nxt in adjList[course]:
                if dfs(nxt) is False:
                    return False
            
            path.remove(course)
            return True

        
        for n in range(numCourses):
            if n not in v:
                if dfs(n) is False:
                    return False

        return True


