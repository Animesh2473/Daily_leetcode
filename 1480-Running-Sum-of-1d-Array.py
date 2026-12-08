class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix = []
        val = 0
        for num in nums:
            val = val + num
            prefix.append(val)

        return prefix
