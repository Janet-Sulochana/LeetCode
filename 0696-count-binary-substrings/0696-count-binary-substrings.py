class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        pre=0
        curr=1
        total=0
        for i in range(1,len(s)):
            if s[i]==s[i-1]:
                curr+=1
            else:
                total+=min(pre,curr)
                pre=curr
                curr=1
        total+=min(pre,curr)
        return total