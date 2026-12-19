class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        word = ''
        for chr in words:
            word += chr
            if word == s:
                return True
            if len(word) > len(s):
                return False
        return False        