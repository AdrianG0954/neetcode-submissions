class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = set()
        visited = set()

        R = len(grid)
        C = len(grid[0])
        q = deque()
        for r in range(R):
            for c in range(C):
                if grid[r][c] == 1:
                    fresh.add((r, c))
                elif grid[r][c] == 2 and (r, c) not in visited:
                    q.append((r, c))
                    visited.add((r, c))

        minutes = 0
        while q:
            for _ in range(len(q)):
                cr, cc = q.popleft()
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    newR, newC = cr + dr, cc + dc

                    if (
                        (newR < 0 or newC < 0)
                        or (newR >= R or newC >= C)
                        or grid[newR][newC] != 1
                        or (newR, newC) in visited
                    ):
                        continue

                    visited.add((newR, newC))
                    fresh.remove((newR, newC))
                    grid[newR][newC] = 2
                    q.append((newR, newC))
            if q:
                minutes += 1

        return -1 if fresh else minutes
