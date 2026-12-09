from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
                    matched = False
                    break
            if matched:
                return True

        return False