class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        R = len(heights)
        C = len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, visit):
            stack = [(r, c)]
            visit.add((r, c))

            while stack:
                cr, cc = stack.pop()
                prevHeight = (cr, cc)
                for dirR, dirC in [(1,0),(-1,0),(0,1),(0,-1)]:
                    newR, newC = cr + dirR, cc + dirC

                    if (
                        ((newR, newC) in visit) or
                        (newR < 0 or newR >= R) or 
                        (newC < 0 or newC >= C) or 
                        (heights[newR][newC] < heights[cr][cc])
                        ):
                        continue
                    stack.append((newR, newC))
                    visit.add((newR, newC))


        for r in range(R):
            dfs(r, 0, pac)
            dfs(r, C - 1, atl)

        for c in range(C):
            dfs(0, c, pac)
            dfs(R - 1, c, atl)

        return list(pac & atl)