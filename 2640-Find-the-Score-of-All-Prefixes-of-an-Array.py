class Solution:
    def findPrefixScore(self, nums: list[int]) -> list[int]:
        max_num,left_sum = 0,0
        mid_res,res = [],[]
        for num in nums:
            max_num = max(max_num,num)
            mid_res.append(num + max_num)
        for num in mid_res:
            left_sum += num
            res.append(left_sum)
        return res