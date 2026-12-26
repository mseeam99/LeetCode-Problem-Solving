class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        slow = 0
        fast = 1
        while fast <= len(nums)-1:
            if nums[slow] == nums[fast]:
                fast += 1
            else:
                slow += 1
                nums[slow] = nums[fast]
                fast += 1
        return slow+1
        



       
        