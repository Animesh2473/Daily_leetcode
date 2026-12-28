class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        hash_map = {}
        for num in arr:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1
        
        rep = list(hash_map.values())
        srep = list(set(rep))

        if len(rep) == len(srep):
            return True
        return False

