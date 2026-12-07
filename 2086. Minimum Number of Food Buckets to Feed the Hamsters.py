class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        placed = set()
        buckets = 0

        for i in range(n):
            if hamsters[i] == "H":
                if (i - 1) in placed:
                    continue
                if i + 1 < n and hamsters[i + 1] == ".":
                    placed.add(i + 1)
                    buckets += 1
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    placed.add(i - 1)
                    buckets += 1
                else:
                    return -1

        return buckets