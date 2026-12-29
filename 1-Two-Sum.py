class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # brute force
        for i in range(len(nums)):
            other = target - nums[i]
            new = nums.copy()
            sliced = new[i+1:]
            if other in sliced:
                return [i,i + 1 + sliced.index(other)]

