class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # 1. hash approach is correct
        # bulbs.sort()
        # freq = {}
        # result = []
        # for bulb in bulbs:
        #     freq[bulb] = freq.get(bulb, 0) + 1

        # for key, value in freq.items():
        #     if value % 2 == 1:
        #         result.append(key)
        # return result

        # 2.set approach is correct
        active = set()

        for bulb in bulbs:
            if bulb in active:
                active.remove(bulb)
            else:
                active.add(bulb)
        return sorted(active)