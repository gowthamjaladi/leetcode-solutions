class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxValue = float('-inf')
        currentSum = 0
        for num in nums:
            currentSum = currentSum + num
            if currentSum > maxValue:
                maxValue = currentSum
            if currentSum < 0:
                currentSum = 0
        return maxValue
            