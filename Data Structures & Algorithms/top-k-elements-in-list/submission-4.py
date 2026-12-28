class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        heap = []
        res = []

        for n in nums:
            if n not in freq:
                freq[n] = 0
            freq[n] += 1

        for key in freq:
            heap.append((freq[key], key))

        heapq.heapify(heap)

        while len(heap) > k:
            heapq.heappop(heap)
        
        for f, n in heap:
            res.append(n)

        return res
