class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
            
        maxLength = 0
        leftPointer = 0
        rightPointer = 0
        hashMapFreq = {}

        while rightPointer <= len(s)-1:
            if s[rightPointer] in hashMapFreq:
                hashMapFreq[s[rightPointer]] += 1
            else:
                hashMapFreq[s[rightPointer]] = 1
            max_frequency = max(hashMapFreq.values())
            valid = (rightPointer-leftPointer+1 - max_frequency <= k)
            if valid == False:
                if leftPointer <= len(s)-1 and s[leftPointer] in hashMapFreq:
                    hashMapFreq[s[leftPointer]]-=1
                    leftPointer += 1
            maxLength = max(maxLength,rightPointer-leftPointer+1)
            rightPointer += 1

        return maxLength
        

             

            



      





        return maxLength


