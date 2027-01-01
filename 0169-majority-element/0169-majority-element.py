class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        element = 0
        count = 0
        finalCount = 0
        for i in range(len(nums)):
            if count == 0:
                element = nums[i]
                count = count + 1
            elif nums[i] == element:
                count = count + 1
            elif nums[i] != element:
                count = count - 1

        for i in range(len(nums)):
            if element == nums[i]:
                finalCount = finalCount + 1
        if finalCount > len(nums) / 2:
            return element

        