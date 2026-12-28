class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:
        alice_total = sum(aliceSizes)
        bob_total = sum(bobSizes)

        diff = (bob_total - alice_total) // 2

        bob_set = set(bobSizes)

        for a in aliceSizes:
            b = a + diff

            if b in bob_set:
                return [a, b]