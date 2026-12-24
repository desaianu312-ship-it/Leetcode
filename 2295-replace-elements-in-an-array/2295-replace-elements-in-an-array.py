class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each value to its current index in nums
        pos = {num: i for i, num in enumerate(nums)}
        
        for old, new in operations:
            idx = pos.pop(old)
            nums[idx] = new
            pos[new] = idx
            
        return nums