class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        if sum(nums) < target:
            return 0
        for i in range(len(nums)):
            if nums[i] == target:
                return 1

        minLength = float("inf")
        leftPointer = 0
        rightPointer = 0
        currentSum = 0

        while rightPointer <= len(nums)-1:
            currentSum += nums[rightPointer]
            rightPointer += 1
            
            while currentSum > target:
                if currentSum - nums[leftPointer] < target:
                    break
                else:
                    currentSum -= nums[leftPointer]
                    leftPointer += 1

            if currentSum >= target:
                minLength = min(minLength,rightPointer-leftPointer)



        return minLength

