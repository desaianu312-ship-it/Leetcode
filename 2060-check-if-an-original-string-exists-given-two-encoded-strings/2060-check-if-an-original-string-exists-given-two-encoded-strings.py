from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, idx: int):
            lengths = []
            val = 0
            k = 0
            while idx + k < len(s) and s[idx + k].isdigit():
                val = val * 10 + int(s[idx + k])
                k += 1
                lengths.append((k, val))
            return lengths

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # s1 has unmatched wildcard characters ahead
            if diff > 0:
                if i < n1:
                    if s1[i].isdigit():
                        for k, val in parse_lengths(s1, i):
                            if dfs(i + k, j, diff - val):
                                return True
                    else:
                        return dfs(i + 1, j, diff - 1)
                return False

            # s2 has unmatched wildcard characters ahead
            if diff < 0:
                if j < n2:
                    if s2[j].isdigit():
                        for k, val in parse_lengths(s2, j):
                            if dfs(i, j + k, diff + val):
                                return True
                    else:
                        return dfs(i, j + 1, diff + 1)
                return False

            # diff == 0: aligned
            if i == n1 or j == n2:
                return False

            if s1[i].isdigit() or s2[j].isdigit():
                if s1[i].isdigit():
                    for k, val in parse_lengths(s1, i):
                        if dfs(i + k, j, -val):
                            return True
                if s2[j].isdigit():
                    for k, val in parse_lengths(s2, j):
                        if dfs(i, j + k, val):
                            return True
                return False

            # Both are letters
            return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)