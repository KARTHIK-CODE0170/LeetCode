class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        if n == 1:
            return s
        s = list(s)
        for i in range(1,n,2):
            x = (ord(s[i-1]) + int(s[i])) % ord('z')
            if not x:
                x = 122
            s[i] = chr(x)
        return ''.join(s)
            