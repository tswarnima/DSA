class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        i = 0
        for l in range(len(s)-1,-1,-1):
            if s[i] == s[l]:
            
                return i
            i+=1
        return -1  
            