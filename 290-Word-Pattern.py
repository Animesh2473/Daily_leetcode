class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        l = s.split()
        hash_map = {}
        r_hash_map = {}
        if len(l) != len(pattern):
            return False
        for a,b in zip(pattern,l):
            if a in hash_map and hash_map[a] != b:
                return False
            if b in r_hash_map and r_hash_map[b] != a:
                return False
            hash_map[a] = b
            r_hash_map[b] = a
        return True