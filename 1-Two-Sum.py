class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map = {}
        for i,num in enumerate(nums):
            val = target - num
            if val in hash_map:
                return [hash_map[val],i]
            
            hash_map[num] = i


