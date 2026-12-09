class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        prefix = []
        val = 0
        for num in nums:
            val = val + num
            prefix.append(val)
        if min(prefix) >= 0 :
            return 1
        else:
            return abs(min(prefix)) + 1