class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        dist = {}
        res = []

        for i in range(len(points)):
            x1, y1 = points[i]
            d = math.sqrt(abs((x1 - 0)**2 + (y1 - 0)**2))
            if d not in dist:
                dist[d] = []
            dist[d].append(i)
            heap.append(d)
        
        heapq.heapify(heap)

        seen = set()
        while len(res) < k:
            d = heapq.heappop(heap)
            if d not in seen:
                for i in dist[d]:
                    res.append(points[i])
            seen.add(d)



        return res