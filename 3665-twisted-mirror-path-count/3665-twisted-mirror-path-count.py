from typing import List


class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = 1_000_000_007
        n = len(grid[0])

        # down[j] = number of ways to enter column j moving DOWN from the cell above
        down = [0] * n
        down[0] = 1  # Start at (0, 0) has 1 initial path entering

        for row in grid:
            right = 0  # Ways to enter current cell moving RIGHT from the left
            for j, cell in enumerate(row):
                if cell == 1:
                    # Mirror deflects: right -> down, down -> right
                    right, down[j] = down[j], right
                else:
                    # Empty cell merges incoming paths and continues both ways
                    ways = (right + down[j]) % MOD
                    right = ways
                    down[j] = ways

        return down[-1]