from collections import Counter
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = Counter(tasks)

        maxHeap = [] # tasks
        for v in counter.values():
            heapq.heappush_max(maxHeap, v)

        time = 0
        minHeap = [] # (timeAvail, tasks)
        while maxHeap or minHeap:
            if not maxHeap:
                time = minHeap[0][0]
            else:
                time += 1

            # if can be enqueued, enqueue.
            while minHeap and time >= minHeap[0][0]:
                _, toAdd = heapq.heappop(minHeap)
                heapq.heappush_max(maxHeap, toAdd)
            
            toProcess = heapq.heappop_max(maxHeap)

            # enqueue after processing
            if toProcess - 1 != 0:
                heapq.heappush(minHeap, (time + n + 1, toProcess - 1))
            
            
            
            

        return time
            
