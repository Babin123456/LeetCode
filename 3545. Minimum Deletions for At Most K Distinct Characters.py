from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        excess = len(freq) - k
        if excess <= 0:
            return 0

        counts = sorted(freq.values())
        return sum(counts[:excess])