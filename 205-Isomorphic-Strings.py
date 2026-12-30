class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        hash_map = {}
        r_hash_map = {}
        for a,b in zip(s,t):
            if a in hash_map and hash_map[a] != b:
                return False
            if b in r_hash_map and r_hash_map[b] != a:    
                return False
            hash_map[a],r_hash_map[b] = b,a
        return True

