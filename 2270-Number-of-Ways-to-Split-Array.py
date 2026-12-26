class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        left_part = 0
        valid = 0
        for i,num in enumerate(nums):
            left_part += num
            right_part = total - left_part if i < n-1 else float('inf')
            if left_part >= right_part:
                valid += 1

        return valid