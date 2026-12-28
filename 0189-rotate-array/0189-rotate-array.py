class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        
        if len(nums) <= 1:
            return
        k = k % len(nums)
        if k == 0:
            return

        # Reverse the entire array
        leftPointer = 0
        rightPointer = len(nums) - 1
        while leftPointer < rightPointer:
            nums[leftPointer], nums[rightPointer] = nums[rightPointer], nums[leftPointer]
            leftPointer += 1
            rightPointer -= 1
        
        # Reverse the first k elements
        leftPointer = 0
        rightPointer = k - 1
        while leftPointer < rightPointer:
            nums[leftPointer], nums[rightPointer] = nums[rightPointer], nums[leftPointer]
            leftPointer += 1
            rightPointer -= 1

        # Reverse the remaining elements
        leftPointer = k
        rightPointer = len(nums) - 1
        while leftPointer < rightPointer:
            nums[leftPointer], nums[rightPointer] = nums[rightPointer], nums[leftPointer]
            leftPointer += 1
            rightPointer -= 1