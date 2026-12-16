from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # pref[i]: longest non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
                
        # suff[i]: longest non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
                
        ans = max(pref)
        
        for i in range(n):
            # Extend left subarray by replacing nums[i]
            if i > 0:
                ans = max(ans, pref[i - 1] + 1)
            # Extend right subarray by replacing nums[i]
            if i < n - 1:
                ans = max(ans, suff[i + 1] + 1)
            # Merge left and right subarrays if boundary elements are compatible
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])
                
        return ans