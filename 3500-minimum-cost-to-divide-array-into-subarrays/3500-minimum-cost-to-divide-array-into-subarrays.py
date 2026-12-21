from itertools import accumulate
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0, *accumulate(nums)]
        C = [0, *accumulate(cost)]
        total_cost = C[n]

        dp = [0] * (n + 1)
        for r in range(1, n + 1):
            best = float("inf")
            p_r = P[r]
            c_r = C[r]
            for l in range(r):
                val = dp[l] + p_r * (c_r - C[l]) + k * (total_cost - C[l])
                if val < best:
                    best = val
            dp[r] = best

        return dp[n]