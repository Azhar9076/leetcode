class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        freq = {}
        result = []
        for bulb in bulbs:
            freq[bulb] = freq.get(bulb, 0) + 1

        for key, value in freq.items():
            if value % 2 == 1:
                result.append(key)
        return result