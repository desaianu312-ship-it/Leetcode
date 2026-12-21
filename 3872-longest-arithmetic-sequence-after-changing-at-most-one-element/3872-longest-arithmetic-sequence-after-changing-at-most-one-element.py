from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        left[1] = 2
        best = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            if left[i] > best:
                best = left[i]

        if best == n:
            return n

        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = min(n, best + 1)

        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2 != 0:
                continue
            d = gap // 2

            if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                l_len = left[i - 1]
            else:
                l_len = 1

            if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                r_len = right[i + 1]
            else:
                r_len = 1

            ans = max(ans, l_len + 1 + r_len)

        return ans