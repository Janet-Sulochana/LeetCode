class Solution:
    def restoreArray(self, adjacentPairs: list[list[int]]) -> list[int]:
        g={}
        for x,y in adjacentPairs:
            g.setdefault(x,[]).append(y)
            g.setdefault(y,[]).append(x)
        st=0
        for n in g:
            if len(g[n])==1:
                st=n
                break
        answer=[st]
        pre=None
        cur=st
        while len(answer)<len(g):
            for nei in g[cur]:
                if nei!=pre:
                    answer.append(nei)
                    pre=cur
                    cur=nei
                    break
        return answer
                    