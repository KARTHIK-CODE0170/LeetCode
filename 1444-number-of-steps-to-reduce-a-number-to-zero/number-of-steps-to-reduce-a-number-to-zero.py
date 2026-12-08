class Solution:
    def numberOfSteps(self, num: int) -> int:
        def ans(num,steps:int = 0):
            if num == 0:
                return steps
            if num & 1:
                return ans(num - 1, steps + 1)
            else:
                return ans(num//2,steps + 1)
        return ans(num)