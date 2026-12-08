class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        total = sum(nums)
        result = []
        left = 0
        for num in nums:
            right = total -left
            left = num + left
            result.append(abs(right-left))
        return result
        
        
