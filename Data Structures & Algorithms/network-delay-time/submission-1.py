class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for src, dst, cost in times:
            graph[src].append((dst, cost)) 

        # time to receive signal
        distances = [float("inf") for i in range(n)]
        
        def helper(start):
            heap = []
            heapq.heappush(heap, (0, start))
            distances[start - 1] = 0

            while heap:
                cost, curr = heapq.heappop(heap)

                for dst, newCost in graph.get(curr, []):
                    total = newCost + cost
                    if distances[dst - 1] <= total:
                        continue
                    
                    distances[dst - 1] = total
                    heapq.heappush(heap, (total , dst))

        helper(k)
        res = 0
        for dist in distances:
            if dist == float("inf"):
                return -1
            res = max(res, dist)

        return res
        