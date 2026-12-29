class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        nums.sort()
        hashMap = defaultdict(list)
        for i in range(len(nums)):
            hashMap[nums[i]].append(i)
    
        answer = []
        visitedQuad = set()

        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):

                    currentSum = nums[i] + nums[j] + nums[k]
                    diff = target - currentSum

                    if diff in hashMap:

                        getArray = hashMap[diff]

                        if getArray[-1] > k:        
                            quadArray = (nums[i], nums[j], nums[k], diff)
                            if quadArray not in visitedQuad:
                                visitedQuad.add(quadArray)
                                
                                answer.append(list(quadArray))
                                    
                            

        return answer
    