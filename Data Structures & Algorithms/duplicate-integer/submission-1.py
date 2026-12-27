class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums = nums
        self.d = {}
        for i in range(0,len(self.nums)):
            if self.nums[i] in self.d:
                return True
            self.d[self.nums[i]] = 1
        return False