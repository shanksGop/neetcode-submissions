import heapq
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        max = []
        d = defaultdict(int)
        for i in range(len(nums)):
            d[nums[i]] +=1
        vals = sorted(d, key=d.get, reverse = True)
        return vals[:k]