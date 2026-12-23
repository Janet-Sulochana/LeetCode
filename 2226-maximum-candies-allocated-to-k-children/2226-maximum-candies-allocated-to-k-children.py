class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        l=1
        h=max(candies)
        answer=0
        while l<=h:
            mid=(l+h)//2
            c=0
            for ch in candies:
                c+=ch//mid
            if c>=k:
                answer=mid
                l=mid+1
            else:
                h=mid-1
        return answer