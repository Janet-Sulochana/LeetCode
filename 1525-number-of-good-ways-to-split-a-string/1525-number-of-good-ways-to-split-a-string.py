class Solution:
    def numSplits(self, s: str) -> int:
        rt={}
        lt={}
        c=0
        for ch in s:
            rt[ch]=rt.get(ch,0)+1
        for j in range(1,len(s)):
            ch=s[j-1]
            lt[ch]=lt.get(ch,0)+1
            rt[ch]-=1
            if rt[ch]==0:
                del rt[ch]
            if len(rt)==len(lt):
                c+=1
        return c