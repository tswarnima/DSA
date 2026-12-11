class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pre[i]: next free index in t after matching s[:i] from the left
        pre = [m + 1] * (n + 1)   # m+1 means "impossible"
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        # suf[i]: latest start index in t so that s[i:] matches from the right
        suf = [-1] * (n + 1)      # -1 means "impossible"
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        # replace s[i]: need a free slot in t between prefix and suffix
        for i in range(n):
            if pre[i] < suf[i + 1]:
                return True
        return False