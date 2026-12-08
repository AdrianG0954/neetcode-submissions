class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [] 
        for n in nums:
            if len(heap) < k:
                heapq.heappush(heap, n)
            else:
                if n > heap[0]:
                    heapq.heapreplace(heap, n)

        return sorted(heap)[0]
        