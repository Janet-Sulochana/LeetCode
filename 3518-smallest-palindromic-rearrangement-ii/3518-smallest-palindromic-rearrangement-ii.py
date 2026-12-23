class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        f={}
        for ch in s:
            if ch in f:
                f[ch]+=1
            else:
                f[ch]=1
        h={}
        mid=""
        for c in f:
            h[c]=f[c]//2
            if f[c]%2!=0:
                mid=c
        def countw(h):
            t=sum(h.values())
            w=1
            limit=1000001
            for f in h.values():
                w*=math.comb(t,f)
                if w>=limit:
                    return limit
                t-=f
            return w
        w=countw(h)
        if k>w:
            return ""
        l=""
        cha=sorted(h)
        t=sum(h.values())
        while t>0:
            for ch in cha:
                if h[ch]==0:continue
                h[ch]-=1
                w=countw(h)
                if k<=w:
                    l+=ch
                    t-=1
                    break
                else:
                    k-=w
                    h[ch]+=1
        return l+mid+l[::-1]
