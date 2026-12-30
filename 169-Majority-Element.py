class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hash_map = {}
        max_value,res= 0,0
        for num in nums:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1
        
        for key,value in hash_map.items():
            if max_value < value:
                max_value = value
                res = key
        return res