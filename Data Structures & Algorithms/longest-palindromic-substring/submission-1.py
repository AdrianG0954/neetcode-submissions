class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = 0
        n = len(s)
        out = ""

        for i in range(n):
            # odd len palindromes
            j = i
            k = i
            while k >= 0 and j < n and s[j] == s[k]:
                if j - k + 1 > res:
                    res = j - k + 1
                    out = s[k:j+1]
                j += 1
                k -= 1

            # even len palindromes
            j = i + 1
            k = i
            while k >= 0 and j < n and s[j] == s[k]:
                if j - k + 1 > res:
                    res = j - k + 1
                    out = s[k:j+1]
                j += 1
                k -= 1
        return out