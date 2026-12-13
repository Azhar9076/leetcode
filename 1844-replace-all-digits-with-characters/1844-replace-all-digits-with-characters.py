class Solution:
    def replaceDigits(self, s: str) -> str:
        result = ''
        for i in range(len(s)):
            if i % 2 == 1:
                result += chr(int(s[i]) + ord(s[i-1])) 
            else:
                result += s[i]
        return result        