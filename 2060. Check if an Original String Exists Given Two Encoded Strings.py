from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_nums(s: str, start: int) -> list[tuple[int, int]]:
            res = []
            val = 0
            k = start
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                res.append((val, k + 1))
                k += 1
            return res

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Option 1: expand a numeric token in s1
            if i < n1 and s1[i].isdigit():
                for val, next_i in parse_nums(s1, i):
                    if dfs(next_i, j, diff + val):
                        return True

            # Option 2: expand a numeric token in s2
            if j < n2 and s2[j].isdigit():
                for val, next_j in parse_nums(s2, j):
                    if dfs(i, next_j, diff - val):
                        return True

            # Option 3: match characters against pending diff
            if diff > 0:
                if j < n2 and s2[j].islower():
                    return dfs(i, j + 1, diff - 1)
            elif diff < 0:
                if i < n1 and s1[i].islower():
                    return dfs(i + 1, j, diff + 1)
            else:
                if i < n1 and j < n2 and s1[i] == s2[j] and s1[i].islower():
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)