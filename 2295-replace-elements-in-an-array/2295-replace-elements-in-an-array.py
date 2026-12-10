class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash = {}
        for index, value in enumerate(nums):
            hash[value] = index

        for old, new in operations:
            index = hash[old]
            nums[index] = new

            del hash[old]
            hash[new] = index
        return nums    
            