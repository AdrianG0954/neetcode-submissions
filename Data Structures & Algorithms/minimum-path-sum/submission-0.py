class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        """
        going left doesnt make sense

        dynamic programming
        """
        R, C = len(grid), len(grid[0])
        cache = {}
        def helper(r, c):
            if (r, c) in cache:
                return cache[(r, c)]
            if r >= R or c >= C:
                return float('inf')
            if r == R - 1 and c == C - 1:
                return grid[r][c]
            
            cache[(r,c)] = grid[r][c] + min(helper(r + 1, c), helper(r, c + 1))
            return cache[(r, c)]

        return helper(0, 0)

            
            
        