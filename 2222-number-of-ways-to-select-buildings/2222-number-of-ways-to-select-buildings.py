class Solution:
    def numberOfWays(self, s: str) -> int:
        z=0
        o=0
        answer=0
        c01=0
        c10=0
        for ch in s:
            if ch=='0':
                answer+=c01
                c10+=o
                z+=1
            else:
                answer+=c10
                c01+=z
                o+=1
        return answer

