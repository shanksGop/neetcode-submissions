from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for i in strs:
            Sorted = "".join(sorted(i))
            groups[Sorted].append(i)
        return list(groups.values())