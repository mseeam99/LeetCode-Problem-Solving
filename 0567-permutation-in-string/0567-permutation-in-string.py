class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        leftPointer = 0
        rightPointer = len(s1)-1
        dynamicHashMapS2 = Counter(s2[leftPointer:rightPointer+1])
    
        while rightPointer <= len(s2)-1:

            if Counter(s1) == dynamicHashMapS2:
                return True
                
            rightPointer += 1
            if rightPointer <= len(s2)-1:
                dynamicHashMapS2[s2[rightPointer]] += 1
            if leftPointer <= len(s2)-1:
                dynamicHashMapS2[s2[leftPointer]] -= 1

            leftPointer += 1


            
            


        return False