class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])

        visited = set()
        def dfs(r, c):
            stack = [(r, c)]
            visited.add((r, c))
            nodes = 0
            while stack:
                cr, cc = stack.pop()
                nodes += 1

                for dr, dc in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                    newR, newC = cr + dr, cc + dc

                    if (
                        (newR < 0 or newC < 0) 
                        or (newR >= R or newC >= C)
                        or ((newR, newC) in visited)
                        or (grid[newR][newC] == 0)
                    ):
                        continue
                    
                    stack.append((newR, newC))
                    visited.add((newR, newC))
            return nodes

        res = 0
        for r in range(R):
            for c in range(C):
                if grid[r][c] == 1 and (r, c) not in visited:
                    res = max(res, dfs(r, c))
        return res
        