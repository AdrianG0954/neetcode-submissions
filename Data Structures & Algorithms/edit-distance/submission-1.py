class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
        three choices:
        delete
        insert 
        modify

        when do they make sense?

        delete: when word1 > word2 (len)
        this we know to be true when we reach the end
        if j == len(word2): (and i != len(word1)):
            return diff

        insert when len word1 < word2
        basically the opposite of the above
        modify when c[i] != c[j]


        three end cases:
        if i == len(word1) and j == len(word2):
            return 0 # as they match

        elif i == len(word1) and j != len(word2):
            # we need to insert len(word2) - i
            return j - i

        else:
            # we need to delete
            return i - j
        """
        n = len(word1)
        m = len(word2)
        memo = {}
        def helper(i, j):
            if (i, j) in memo:
                return memo[(i, j)]
            if i == n and j == m:
                return 0 # they match
            elif i == n and j != m:
                return m - j # insert needed
            elif i != n and j == m:
                return n - i # deletions needed

            res = float("inf")
            if word1[i] == word2[j]:
                res = min(res, helper(i + 1, j + 1))
            else:
                res = min(1 + helper(i, j + 1), 1 + helper(i + 1, j), 1 + helper(i + 1, j + 1))
            
            memo[(i, j)] = res
            return memo[(i, j)]

        return helper(0, 0)