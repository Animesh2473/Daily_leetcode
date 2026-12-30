class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hash_map = {}
        max_val,val = 0,0
        for num in nums:
            hash_map[num] = hash_map.get(num,0) + 1
            val,max_val = (num,hash_map[num]) if hash_map[num] > max_val else (val,max_val)
        return val