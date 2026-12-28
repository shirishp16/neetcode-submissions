class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []

        for i in range(len(points)):
            x1, y1 = points[i]
            d = math.sqrt(abs((x1 - 0)**2 + (y1 - 0)**2))
            heap.append((d, i))
        
        heapq.heapify(heap)

        while len(res) < k:
            d, i = heapq.heappop(heap)
            res.append(points[i])


        return res