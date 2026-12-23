class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        hashMap = {}
        hashMap[0] = 1

        currentSum = 0
        count = 0

        for i in range(len(nums)):
            currentSum += nums[i]
            diff = currentSum - k

            if diff in hashMap:
                count += hashMap[diff] 
                
            else:
                count += 0
                
        
        
            if currentSum in hashMap:
                hashMap[currentSum] += 1
            else:
                hashMap[currentSum] = 1
            






        return count