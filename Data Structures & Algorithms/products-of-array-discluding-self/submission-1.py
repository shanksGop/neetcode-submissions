class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        right = []
        result = []

        productL = 1
        productR = 1

        for i in range(len(nums)):
            left.append(productL)
            productL *= nums[i]

        for i in range(len(nums) - 1, -1, -1):
            right.append(productR)
            productR *= nums[i]

        right.reverse()

        for i in range(len(nums)):
            result.append(left[i] * right[i])

        return result