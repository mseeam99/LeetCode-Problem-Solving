class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        mySet = set()

        leftPointer = 0
        rightPointer = 0

        maxLength = 0

        while rightPointer <= len(s)-1:
            if s[rightPointer] not in mySet:
                mySet.add(s[rightPointer])
                rightPointer += 1
                maxLength = max(maxLength,rightPointer-leftPointer)
            else:
                while s[rightPointer]  in mySet:
                    mySet.remove(s[leftPointer])
                    leftPointer += 1

        return maxLength
            




