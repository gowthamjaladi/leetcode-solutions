class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count1 = 0; count2 = 0
        element1 = 0; element2 = 0
        for num in nums:
            if count1 == 0 and element2 != num:
                element1 = num
                count1 = count1 + 1
            elif count2 == 0 and element1 != num:
                element2 = num
                count2 = count2 + 1
            elif element1 == num:
                count1 = count1 + 1
            elif element2 == num:
                count2 = count2 + 1
            else:
                count1 = count1 - 1 
                count2 = count2 - 1
        
        result = []
        fc1 = 0; fc2 = 0
        for num in nums:
            if element1 == num: 
                fc1 = fc1 + 1
            elif element2 == num:
                fc2 = fc2 + 1
        if fc1 > len(nums) / 3:
            result.append(element1)
        if fc2 > len(nums) / 3:
            result.append(element2)

        return result
