class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        left_sum = 0
        min_value,idx = float('inf'),0
        for i,num in enumerate(nums):
            left_sum += num
            right_avg = left_sum//(i+1)
            left_avg = (total-left_sum)//(n-i-1) if i < n-1 else 0
            current_avg_diff = abs(right_avg-left_avg)
            if current_avg_diff < min_value:
                min_value = current_avg_diff
                idx = i
        return idx