class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        f = {}

        for ch in s:
            if ch in f:
                f[ch] += 1
            else:
                f[ch] = 1

        h = {}
        mid = ""

        for c in f:
            h[c] = f[c] // 2

            if f[c] % 2 != 0:
                mid = c

        t = sum(h.values())
        ways = 1

        for freq in h.values():
            ways *= math.comb(t, freq)
            t -= freq

        if k > ways:
            return ""

        t = sum(h.values())
        l = ""
        cha = sorted(h)

        while t > 0:
            for ch in cha:
                if h[ch] == 0:
                    continue

                new_ways = ways * h[ch] // t

                if k <= new_ways:
                    l += ch
                    h[ch] -= 1
                    ways = new_ways
                    t -= 1
                    break

                else:
                    k -= new_ways

        return l + mid + l[::-1]