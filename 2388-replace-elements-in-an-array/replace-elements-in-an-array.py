class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index = dict()
        for i in range(len(nums)):
            index[nums[i]] = i
        for i in range(len(operations)):
            key = operations[i][0]
            if operations[i][0] in index:
                nums[index[key]] = operations[i][1]
                index[operations[i][1]] = index[key]
                del index[key]
        return nums