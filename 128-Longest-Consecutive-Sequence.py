class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        nums = sorted(set(nums))
        left = 0
        longest = 1
        for right in range(1,len(nums)):
            if nums[right] == nums[right-1] + 1:
                longest = max(longest,right-left+1)
            else:
                left = right
        return longest