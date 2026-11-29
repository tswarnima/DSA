class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        # Create a sorted copy of the array
        sorted_arr = sorted(arr)

        freq = {}
        rank = 1

        for num in sorted_arr:
            if num not in freq:
                freq[num] = rank
                rank += 1
        res = [freq[num] for num in arr]
        return res 