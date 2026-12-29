class Solution:
    
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = (1 << n) - 1
        memo: dict[int, int] = {}

        def dfs(mask: int) -> int:
            if mask == full_mask:
                return 0
            if mask in memo:
                return memo[mask]

            pos = mask.bit_count() + 1
            best = 0

            for u in range(n):
                if (mask >> u) & 1:
                    continue
                if (mask & prereq[u]) != prereq[u]:
                    continue
                val = score[u] * pos + dfs(mask | (1 << u))
                if val > best:
                    best = val

            memo[mask] = best
            return best

        return dfs(0)