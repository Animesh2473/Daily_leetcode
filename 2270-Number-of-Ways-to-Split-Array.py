class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        left_part = 0
        valid = 0
        for i in range(len(nums)-1):
            left_part += nums[i]
            right_part = total - left_part
            if left_part >= right_part:
                valid += 1

        return valid