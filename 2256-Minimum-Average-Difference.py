class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix = []
        val = 0
        min_value,idx = float('inf'),0
        for num in nums:
            prefix.append(val+num)
            val += num
        postfix = []
        for i in range(len(nums)):
            postfix.append(prefix[-1]-prefix[i])
        avg_diff = []
        for i in range(len(nums)):
            right_idx = prefix[i]//(i+1)
            if i == len(nums)-1:
                left_idx = 0
            else:
                left_idx = postfix[i]//(len(nums)-i-1)
            
            current_avg_diff = abs(right_idx-left_idx)
            if current_avg_diff < min_value:
                min_value = current_avg_diff
                idx = i
        return idx