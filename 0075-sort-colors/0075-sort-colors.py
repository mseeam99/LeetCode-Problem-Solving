"""
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        nums[:] = self.marge(nums)
    def marge(self, nums):
        if len(nums) <= 1:
            return nums
        middle = len(nums) // 2
        left = self.marge(nums[:middle])
        right = self.marge(nums[middle:])
        return self.sort(left, right)
    def sort(self, left, right):
        array = []
        pointerOne = 0
        pointerTwo = 0
        while pointerOne < len(left) and pointerTwo < len(right):
            if left[pointerOne] < right[pointerTwo]:
                array.append(left[pointerOne])
                pointerOne += 1
            else:
                array.append(right[pointerTwo])
                pointerTwo += 1
        while pointerOne < len(left):
            array.append(left[pointerOne])
            pointerOne += 1
        while pointerTwo < len(right):
            array.append(right[pointerTwo])
            pointerTwo += 1
        return array
"""
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        bucketArray = [0] * (max(nums)+1)
        for i in range(len(nums)):
            bucketArray[nums[i]] += 1
        pointerOne = 0
        pointerTwo = 0
        while pointerOne < len(nums) or pointerTwo < len(bucketArray):
            if bucketArray[pointerTwo] > 0:
                nums[pointerOne] = pointerTwo
                bucketArray[pointerTwo] -= 1
                pointerOne += 1
            else:
                pointerTwo += 1
        return nums