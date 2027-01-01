class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        prefix = 1; suffix = 1
        maxi = float('-inf')
        for i in range(len(nums)):
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1
            prefix = prefix * nums[i]
            suffix = suffix * nums[len(nums) - i - 1]
            maxi = max(maxi, max(suffix, prefix))
        return maxi
        