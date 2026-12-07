class Solution:
    def god(self,level,n,ans,par,sum):
        if level == 2 * n and sum == 0:
            ans.append(par)
            return
        if par.count('(') < n:
            self.god(level + 1,n,ans,par + '(',sum + 1)
        if sum > 0:
            self.god(level + 1,n,ans,par + ')',sum - 1)
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []
        par = ""
        self.god(0,n,ans,"",0)
        return ans