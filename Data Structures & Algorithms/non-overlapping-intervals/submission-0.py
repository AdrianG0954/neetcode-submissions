class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
        sorting required (ends)

        [1,10],[5,6],[8,20]

        [1, 2], [2, 4]
        """
        intervals.sort(key=lambda x: x[1])
        prevEnd = intervals[0][1]

        res = 0
        for i in range(1, len(intervals)):
            currStart = intervals[i][0]
            if prevEnd > currStart:
                res += 1
            else:
                prevEnd = intervals[i][1]
        return res

        