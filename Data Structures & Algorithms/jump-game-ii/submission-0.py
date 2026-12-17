class Solution:
    def jump(self, nums: List[int]) -> int:
        cache = {}
        def helper(idx):
            if idx in cache:
                return cache[idx]
            if idx >= len(nums) - 1:
                return 0

            res = float("inf")
            for i in range(1, nums[idx] + 1):
                res = min(res, 1 + helper(idx + i))
            
            cache[idx] = res
            return cache[idx]

        return helper(0)
        