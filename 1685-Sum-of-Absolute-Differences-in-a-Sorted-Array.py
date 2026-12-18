class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        total_sum = sum(nums)
        left_sum = 0
        res = []
        for i,num in enumerate(nums):
            left_size,right_size = i,len(nums)-i-1
            right_sum = total_sum - num - left_sum
            res.append( left_size*num - left_sum + 
                right_sum - right_size*num)
            left_sum += num

        return res
        
