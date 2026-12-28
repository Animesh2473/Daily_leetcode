class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_map = {}
        for c in s:
            if c in hash_map:
                hash_map[c] += 1
            else:
                hash_map[c] = 1
        values = list(hash_map.values())

        for key,value in hash_map.items():
            if value == 1:
                index = s.index(key)
                return len(s[:index])
                
        return -1