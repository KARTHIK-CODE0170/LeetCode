class Solution(object):
    def strStr(self, haystack, needle):
        if not needle:
            return 0

        right = 0
        while right <= len(haystack) - len(needle):
            if haystack[right] == needle[0]:
                idx = right
                match = 1
                for ch in needle:
                    if haystack[idx] != ch:
                        match = 0
                        break
                    idx += 1
                if match:
                    return right
            right += 1
        return -1