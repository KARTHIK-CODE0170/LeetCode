class Solution:
    def generate(self,n,level,sum,ans,par):
        if level == 2 * n and sum == 0:
            ans.append(par)
            return
        if par.count('(') < n:
            self.generate(n,level + 1,sum + 1,ans,par + '(')
        if sum > 0:
            self.generate(n,level + 1,sum - 1,ans,par + ')')


    def generateParenthesis(self, n: int) -> list[str]:
        ans,par = [],""
        self.generate(n,0,0,ans,par)
        return ans