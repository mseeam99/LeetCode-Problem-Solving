class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        previousOne = None
        previousTwo = None
        oneCount = 0
        twoCount = 0
        for i in range(len(nums)):
            if nums[i] == previousOne:
                oneCount += 1
            elif nums[i] == previousTwo:
                twoCount += 1
            elif oneCount == 0:
                previousOne = nums[i]
                oneCount = 1
            elif twoCount == 0:
                previousTwo = nums[i]
                twoCount = 1
            elif nums[i] != previousOne and nums[i] != previousTwo:
                oneCount -= 1
                twoCount -= 1
           
                
        oneCount = 0
        twoCount = 0
        for i in range(len(nums)):
            if nums[i] == previousOne:
                oneCount += 1
            elif nums[i] == previousTwo:
                twoCount += 1
        res = []
        if oneCount > len(nums)//3:
            res.append(previousOne)
        if twoCount > len(nums)//3:
            res.append(previousTwo)
        return res

        
        

        