class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [m] * (n + 1)
        pref[0] = -1
        t_idx = 0
        for i in range(n):
            while t_idx < m and t[t_idx] != s[i]:
                t_idx += 1
            if t_idx < m:
                pref[i + 1] = t_idx
                t_idx += 1
            else:
                break

        if pref[n] < m:
            return True

        suff = [-1] * n
        t_idx = m - 1
        for i in range(n - 1, -1, -1):
            while t_idx >= 0 and t[t_idx] != s[i]:
                t_idx -= 1
            if t_idx >= 0:
                suff[i] = t_idx
                t_idx -= 1
            else:
                break

        for i in range(n):
            left_bound = pref[i]
            right_bound = suff[i] if i + 1 < n else m
            if left_bound + 1 < right_bound:
                return True

        return False
