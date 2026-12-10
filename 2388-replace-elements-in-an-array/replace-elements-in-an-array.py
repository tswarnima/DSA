
class Solution:
    def arrayChange(self, nums, operations):
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for i in range(len(operations)):
            old = operations[i][0]
            new = operations[i][1]

            index = pos[old]

            nums[index] = new

            pos[new] = index
            del pos[old]

        return nums
