class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int,
                    need1: int, need2: int) -> int:

        # Case 1: Buy only individual items
        cost_a = need1 * cost1 + need2 * cost2

        # Case 2: Buy only items that satisfy both requirements
        cost_b = max(need1, need2) * costBoth

        # Case 3: Use shared items for the common requirement,
        # then individual items for the remaining requirement
        common = min(need1, need2)

        cost_c = (
            common * costBoth
            + (need1 - common) * cost1
            + (need2 - common) * cost2
        )

        return min(cost_a, cost_b, cost_c)
