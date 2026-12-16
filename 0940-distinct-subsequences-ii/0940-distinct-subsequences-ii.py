class Solution:
    def distinctSubseqII(self, s: str) -> int:
        MOD = 10**9 + 7
        ends = [0] * 26  # distinct non-empty subsequences ending with 'a' + i

        for ch in s:
            idx = ord(ch) - ord('a')
            total_before = sum(ends) % MOD
            ends[idx] = (total_before + 1) % MOD

        return sum(ends) % MOD