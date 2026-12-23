class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        result = []
        for i in range(len(mat)):
            soldier = sum(mat[i])
            result.append((soldier, i))
        result.sort()
        return [i for soldier, i in result[:k]]