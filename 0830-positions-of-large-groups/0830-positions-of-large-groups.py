class Solution:
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        left = 0
        result = []
        length = 0
        for right in range(len(s)):
            if right == len(s) - 1 or s[right] != s[right + 1]:
                length = right - left + 1
                
                if length >= 3:
                    result.append([left, right])
                left = right + 1
        return result
                    