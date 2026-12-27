class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d= {}
        FI = 0
        LI = 0
        T1 = 0
        T1done = False
        T2done = False
        T2 = 0
        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0)+1
        for i in range(len(nums)):
            if nums[i] * 2 == target and d[nums[i]] < 2:
                continue
            if (target - nums[i]) in d:
                T1 = nums[i]
                T2 = target - nums[i]
                break
        for i in range(len(nums)):
            if nums[i] == T1 and not T1done:
                FI = i
                T1done = True
            elif nums[i] == T2 and not T2done:
                LI = i
                T2done = True
        return [FI, LI]
        