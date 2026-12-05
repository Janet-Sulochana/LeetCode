class Solution:
    def sumBase(self, n: int, k: int) -> int:
        ds=0
        while n>0:
            ds+=n%k
            n//=k
        return ds