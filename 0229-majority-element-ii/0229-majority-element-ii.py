class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        previousValueOne = None
        previousValueTwo = None
        
        countOne = 0
        countTwo = 0

        for i in range(len(nums)):

            if nums[i] == previousValueOne:
                countOne += 1

            elif nums[i] == previousValueTwo:
                countTwo += 1

            elif countOne == 0:
                previousValueOne = nums[i]
                countOne = 1

            elif countTwo == 0:
                previousValueTwo = nums[i]
                countTwo = 1

            else:
                countOne -= 1
                countTwo -= 1

        # Verify actual frequencies
        countOne = 0
        countTwo = 0

        for i in range(len(nums)):

            if nums[i] == previousValueOne:
                countOne += 1

            elif nums[i] == previousValueTwo:
                countTwo += 1

        result = []

        if countOne > len(nums) // 3:
            result.append(previousValueOne)

        if countTwo > len(nums) // 3:
            result.append(previousValueTwo)

        return result