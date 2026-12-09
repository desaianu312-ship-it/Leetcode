from typing import List

class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        def digit_sum(x: int) -> int:
            total = 0
            while x > 0:
                total += x % 10
                x //= 10
            return total

        n = len(nums)
        # Store (digit_sum, value, original_index) to sort by digit sum, then value
        indexed = [(digit_sum(num), num, i) for i, num in enumerate(nums)]
        indexed.sort()

        # Extract the permutation of original indices
        perm = [item[2] for item in indexed]

        visited = [False] * n
        cycles = 0

        for i in range(n):
            if not visited[i]:
                cycles += 1
                curr = i
                while not visited[curr]:
                    visited[curr] = True
                    curr = perm[curr]

        return n - cycles