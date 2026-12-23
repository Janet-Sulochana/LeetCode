class Solution:
    def minNonZeroProduct(self, p: int) -> int:
        maxi=(1<<p)-1
        sec=maxi-1
        c=(1<<(p-1))-1
        mod=10**9+7
        return maxi*pow(sec,c,mod)%mod