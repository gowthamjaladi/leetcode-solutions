class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        List = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = i + 1
            k = n - 1
            while(j < k):
                result = nums[i] + nums[j] + nums[k]
                if(result == 0):
                    List.append([nums[i], nums[j], nums[k]])
                    j = j + 1
                    k = k - 1
                    while(j < k and nums[j] == nums[j - 1]):
                        j = j + 1
                    while(j < k and nums[k] == nums[k + 1]):
                        k = k - 1
                elif result > 0:
                    k = k - 1
                else:
                    j = j + 1
        return List 
        