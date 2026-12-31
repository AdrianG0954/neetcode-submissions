class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def helper(i, curr):
            if i > n:
                if len(curr) == k:
                    res.append(curr[:])
                return

            helper(i + 1, curr)

            curr.append(i)
            helper(i + 1, curr)
            curr.pop()

        helper(1, [])
        return res
        