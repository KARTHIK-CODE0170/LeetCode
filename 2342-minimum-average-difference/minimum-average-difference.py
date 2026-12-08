class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_ans = float('inf')
        min_idx = 0
        prefix, suffix = [],[]
        pre_sum, suf_sum = 0, 0
        i,j = 0,-1
        while i < len(nums):
            pre_sum = pre_sum + nums[i]
            suf_sum = suf_sum + nums[j]
            prefix.append(pre_sum)
            suffix.append(suf_sum)
            i += 1
            j -= 1       
        if len(nums) == 1:
            return 0
        i,j = 0, len(nums) - 2
        while i < len(nums):
            temp_ans = 0
            if i == len(nums) - 1:
                temp_ans = prefix[i]/(i + 1)
            else:
                temp_ans = abs((prefix[i]//(i + 1))-(suffix[j]//(j + 1))) #(len(nums)-i-1)
            if temp_ans < min_ans:
                min_ans = temp_ans
                min_idx = i
            i += 1
            j -= 1
        return min_idx


