class Solution:
    def god(self,idx,nums,ans,temp):
        if idx == len(nums):
            ans.append(temp[:])
            return
        #pick
        temp.append(nums[idx])
        self.god(idx + 1,nums,ans,temp)
        #non pick
        temp.pop()
        self.god(idx + 1,nums,ans,temp)

    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        self.god(0,nums,ans,[])
        return ans