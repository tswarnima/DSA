class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        n = len(s)
        ans =-1

        for i in range(len(s)):
            if s[i] == s[n-i-1]:
                ans = n-i-1
                
        return ans         