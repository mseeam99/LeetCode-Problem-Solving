class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        leftPointer = 0
        rightPointer = len(s1)-1
        while rightPointer <= len(s2)-1:
            newCOunter = Counter(s2[leftPointer:rightPointer+1])
            if Counter(s1) == newCOunter:
                return True
            leftPointer += 1
            rightPointer += 1
        return False



      