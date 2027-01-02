class Solution:
    def secondHighest(self, s: str) -> int:
        result = []
        for ch in s:
            if ch.isdigit():
                result.append(int(ch))
        result.sort(reverse = True)
        if max(result) != result[1]:
            return result[1]
        return -1 