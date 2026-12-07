from typing import List
from math import gcd

class Solution:
    def subarrayGCD(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = 0

        for start in range(n):
            current_gcd = 0
            for end in range(start, n):
                current_gcd = gcd(current_gcd, nums[end])
                if current_gcd == k:
                    count += 1
                if current_gcd == 1 and k != 1:
                    break

        return count