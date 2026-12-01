class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        maxno = max(nums)
        maxindex = nums.index(maxno)

        for num in nums:
            if num != maxno and maxno < 2 * num:
                return -1
        return maxindex        