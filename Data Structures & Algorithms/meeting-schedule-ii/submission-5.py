"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = []
        end = []
        for interval in intervals:
            start.append(interval.start)
            end.append(interval.end)
        start.sort()
        end.sort()

        i, j = 0, 0
        local_res = 0
        res = float('-inf')
        while i < len(start):
            if start[i] < end[j]:
                local_res += 1
                i += 1
            else:
                local_res -= 1
                j += 1
            res = max(res, local_res)

        return res if res != float('-inf') else 0
        