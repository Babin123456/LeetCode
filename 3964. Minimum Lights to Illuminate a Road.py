class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        ans = 0
        cov_until = -1
        for i in range(n):
            if covered[i] or i <= cov_until:
                continue
            ans += 1
            pos = min(n - 1, i + 1)
            cov_until = min(n - 1, pos + 1)

        return ans