class Solution:
    def replaceDigits(self, s: str) -> str:
        if len(s) == 1:
            return s
        s = list(s)
        for i in range(1,len(s),2):
            x = ord(s[i-1]) + int(s[i])
            x = x % 122
            if not x:
                x = 122
            s[i] = chr(x)
        return ''.join(s)