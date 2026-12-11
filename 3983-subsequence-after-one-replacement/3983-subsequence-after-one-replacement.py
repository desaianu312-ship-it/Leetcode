class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # 1. Check if s is already a subsequence of t (0 replacements)
        j = 0
        for ch in t:
            if j < n and s[j] == ch:
                j += 1
        if j == n:
            return True

        # 2. earliest[i]: smallest index in t after matching s[0..i-1]
        earliest = [m + 1] * (n + 1)
        earliest[0] = 0
        p = 0
        for i in range(n):
            while p < m and t[p] != s[i]:
                p += 1
            if p == m:
                break
            earliest[i + 1] = p + 1
            p += 1

        # 3. max_idx[i]: largest index in t where replaced s[i] can sit
        #    while still matching s[i+1..n-1] after it
        max_idx = [-1] * n
        r = m - 1
        # For i = n - 1, there are no characters after s[n - 1],
        # so the replacement can sit anywhere up to m - 1.
        max_idx[n - 1] = m - 1

        for i in range(n - 2, -1, -1):
            # We need to match s[i + 1] at or before r
            while r >= 0 and t[r] != s[i + 1]:
                r -= 1
            if r < 0:
                break
            # Replacement for s[i] must come strictly before this match of s[i + 1]
            max_idx[i] = r - 1
            r -= 1

        # 4. Try replacing s[i] for each i in 0..n-1
        for i in range(n):
            if earliest[i] <= m and max_idx[i] >= 0 and earliest[i] <= max_idx[i]:
                return True

        return False