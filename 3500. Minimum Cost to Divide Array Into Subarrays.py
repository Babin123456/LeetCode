class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        S = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            S[i + 1] = S[i] + cost[i]

        total_cost = S[n]
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            best = float("inf")
            suf_k = k * (total_cost - S[i])
            for r in range(i, n):
                cur = P[r + 1] * (S[r + 1] - S[i]) + suf_k + dp[r + 1]
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0]