class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}
        for i in range(len(nums)):
            n2 = target - nums[i]
            if n2 in d:
                return [d[n2],i]
            d[nums[i]] = i

