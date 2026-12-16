class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        l=[1]*n
        r=[1]*n
        for i in range(1,n):
            if nums[i-1]<=nums[i]:
                l[i]=l[i-1]+1
        for j in range(n-2,-1,-1):
            if nums[j]<=nums[j+1]:
                r[j]=r[j+1]+1
        answer=min(max(l)+1,n)
        for k in range(1,n-1):
            if nums[k-1]<=nums[k+1]:
                answer=max(answer,l[k-1]+1+r[k+1])
        return answer