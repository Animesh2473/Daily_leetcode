class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = {}
        for word in strs:
            key = ''.join(sorted(word))

            if key not in hashmap.keys():
                hashmap[key] = []
            
            hashmap[key].append(word)

        return list(hashmap.values())