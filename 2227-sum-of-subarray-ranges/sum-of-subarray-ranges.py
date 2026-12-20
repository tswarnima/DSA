class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
        s = 0
        n = len(nums)
        ad = 0

        for i in range (n):
            l = nums[i] 
            s= nums[i]

            for j in range(i,n):
                l = max(l,nums[j])
                s = min(s,nums[j])

                ad = ad+(l-s)
        return ad        