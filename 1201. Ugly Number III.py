import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        abc = math.lcm(a, b, c)

        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // abc
            )

        lo, hi = 1, min(n * min(a, b, c), 2 * 10**9)
        while lo < hi:
            mid = (lo + hi) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo