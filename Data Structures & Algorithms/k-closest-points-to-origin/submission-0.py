from math import sqrt
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        sqrt((x1 - x2)^2 + (y1 - y2)^2))
        
        min
        """
        heap = [] # max (dist, (x, y))
        for x, y in points:
            dist = sqrt(x**2 + y**2)
            if len(heap) < k:
                heapq.heappush_max(heap, (dist, (x, y)))
            elif dist < heap[0][0]:
                heapq.heapreplace_max(heap, (dist, (x, y)))

        return [x[1] for x in heap]
        