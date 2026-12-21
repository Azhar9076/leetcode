class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n = len(arr)
        total = 0
        for i in range(n):
            odd = ((i + 1)*(n - i) + 1) // 2
            total += arr[i] * odd
        return total