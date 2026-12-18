class Solution:
    def findPrefixScore(self, nums: list[int]) -> list[int]:
        max_num,left_sum = 0,0
        res = []
        for num in nums:
            max_num = max(max_num,num)
            left_sum += (num + max_num)
            res.append(left_sum)
        return res