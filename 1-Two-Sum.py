class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # brute force
        for i in range(len(nums)):
            other = target - nums[i]
            sliced = nums[i+1:]
            if other in sliced:
                return [i,i + 1 + sliced.index(other)]

