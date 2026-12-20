class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_extremes(is_max: bool) -> int:
            prev_idx = [-1] * n
            next_idx = [n] * n
            stack = []

            for i in range(n):
                while stack and (
                    nums[stack[-1]] < nums[i] if is_max else nums[stack[-1]] > nums[i]
                ):
                    next_idx[stack.pop()] = i
                prev_idx[i] = stack[-1] if stack else -1
                stack.append(i)

            total = 0
            for i in range(n):
                left = i - prev_idx[i]
                right = next_idx[i] - i
                total += nums[i] * left * right
            return total

        return sum_extremes(True) - sum_extremes(False)