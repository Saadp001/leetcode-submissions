class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hm = {}
        for idx, num in enumerate(nums):
            hm[num] = idx

        for i, j in operations:
            if i in hm:
                nums[hm[i]] = j
                hm[j] = hm[i]
        return nums        