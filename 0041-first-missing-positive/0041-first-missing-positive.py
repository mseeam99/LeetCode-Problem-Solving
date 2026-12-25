class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        index = 0
        while index < len(nums):
            correct = nums[index]-1
            if 1 <= nums[index] <= len(nums) and nums[index] != nums[correct]:
                nums[index],nums[correct] = nums[correct] ,nums[index] 
            else:
                index += 1
        for i in range(len(nums)):
            if nums[i] != i+1:
                return i+1
        return len(nums)+1