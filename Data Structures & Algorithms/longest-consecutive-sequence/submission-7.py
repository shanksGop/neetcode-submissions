class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        previous = 0
        conseq = False
        arr = []
        snums = sorted(set(nums))

        for i in range(1, len(snums)):
            if len(arr) == 0 and snums[i] == snums[i-1] + 1:
                arr.append(snums[i-1])
                arr.append(snums[i])
                conseq = True

            elif snums[i] == snums[i-1] + 1 and conseq:
                arr.append(snums[i])

            else:
                previous = max(previous, len(arr))
                arr = []
                conseq = False

        if len(nums) != 0:
            previous = max(previous, len(arr), 1)

        return previous