class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        hashMap = defaultdict(list)
        for i in range(len(nums)):
            hashMap[nums[i]].append(i)  

        answers = []
        visitedTriplet = set()

        for i in range(len(nums)):
            
            for j in range(i + 1, len(nums)):
            
                currentSum = nums[i] + nums[j]
                diffNeed = 0-currentSum

                arrayOfIndices = hashMap[diffNeed]

                if arrayOfIndices and arrayOfIndices[-1] > j:

                    if (nums[i], nums[j], diffNeed) not in visitedTriplet:
                        visitedTriplet.add((nums[i], nums[j], diffNeed))
                    
                        answers.append([nums[i], nums[j], diffNeed])

        return answers