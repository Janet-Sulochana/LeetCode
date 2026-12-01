class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        t="balloon"
        return min (text.count(i)//t.count(i) for i in set(t))