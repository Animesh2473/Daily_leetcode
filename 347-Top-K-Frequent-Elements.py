class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        f = {}
        result = []
        for num in nums:
            f[num] = f.get(num,0)+1
        sorted_dict = dict(sorted(f.items(),key = lambda x:x[1], reverse = True))
        s_v = list(sorted_dict.keys())
        for i in range(k):
            result.append(s_v[i])
        return result