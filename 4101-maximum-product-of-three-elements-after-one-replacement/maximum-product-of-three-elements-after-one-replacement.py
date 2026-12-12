class Solution:
    def maxProduct(self, nums):
        maxEl = 0
        secondMaxEl = 0

        for i in range(len(nums)):
            if abs(nums[i]) > maxEl:
                secondMaxEl = maxEl
                maxEl = abs(nums[i])

            elif abs(nums[i]) > secondMaxEl:
                secondMaxEl = abs(nums[i])

        return maxEl * secondMaxEl * 100000