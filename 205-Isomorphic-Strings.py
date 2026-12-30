class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hash_map = {}
        r_hash_map = {}
        for i in range(len(s)):
            if s[i] in hash_map and hash_map[s[i]] != t[i]:
                return False
            if t[i] in r_hash_map and r_hash_map[t[i]] != s[i]:    
                return False
            hash_map[s[i]],r_hash_map[t[i]] = t[i],s[i]
        return True

