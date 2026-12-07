class Solution:
    def god(self,num,power):
        if power == 0:
            return 1
        elif power % 2 == 0:
            return self.god(num * num,power//2)
        else:
            return num * self.god(num*num,(power-1)//2)
    def myPow(self, x: float, n: int) -> float:
        return 1/self.god(x,abs(n)) if n < 0 else self.god(x,n) 