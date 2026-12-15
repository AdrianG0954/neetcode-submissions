class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        R = len(grid)
        C = len(grid[0])

        def bfs(r, c):
            q = deque([(r, c)])
            dist = 0
            while q:
                dist += 1
                for _ in range(len(q)):
                    cr, cc = q.popleft()

                    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        newR, newC = cr + dr, cc + dc

                        if (
                            (newR < 0 or newC < 0)
                            or (newR >= R or newC >= C)
                            or (grid[newR][newC] == -1)
                            or (dist >= grid[newR][newC])
                        ):
                            continue
                        grid[newR][newC] = dist
                        q.append((newR, newC))

        for r in range(R):
            for c in range(C):
                if grid[r][c] == 0:
                    bfs(r, c)
