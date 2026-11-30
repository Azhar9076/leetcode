class Solution:
    def findGCD(self, nums: list[int]) -> int:
        minNo = min(nums)
        maxNo = max(nums)

        while minNo != 0:
            maxNo, minNo = minNo, maxNo % minNo
        return maxNo    