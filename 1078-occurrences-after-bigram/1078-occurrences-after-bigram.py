class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        word = text.split()
        result = []

        for i in range(len(word) - 2):
            if word[i] == first and word[i + 1] == second:
                result.append(word[i+2])
        return result