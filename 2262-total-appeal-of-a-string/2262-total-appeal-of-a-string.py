class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        cur = 0
        ans = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            cur += i - last[idx]
            last[idx] = i
            ans += cur

        return ans