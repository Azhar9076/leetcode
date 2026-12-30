class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}

        for ar in arr:
            freq[ar] = freq.get(ar, 0) + 1
        
        count = 0
        for key, value in freq.items():
            if value == 1:
                count += 1
            if count == k:
                return key
        return ''