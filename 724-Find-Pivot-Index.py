class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum,total_sum = 0,sum(nums)
        for i in range(len(nums)):
            right_sum = total_sum - nums[i] - left_sum
            if left_sum == right_sum:
                return i
            left_sum += nums[i]
        return -1
            
        
