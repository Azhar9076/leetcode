class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash = {}

        for ch in s:
            hash[ch] = hash.get(ch, 0) + 1

        if len(hash) <= k:
            return 0
        freq = sorted(hash.values())
        return sum(freq[:len(hash) - k])