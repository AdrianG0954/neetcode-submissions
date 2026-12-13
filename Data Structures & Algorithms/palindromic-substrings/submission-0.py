class Solution:
    def countSubstrings(self, s: str) -> int:
        # odd len
        # even len: noon
        res = 0
        n = len(s)
        for i in range(n):
            # odd len
            l, r = i, i
            while (l > -1 and r < n) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

            # even
            l, r = i, i + 1
            while (l > -1 and r < n) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

        return res
            
        