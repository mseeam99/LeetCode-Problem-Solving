class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        pointerOne = 0
        pointerTwo = 0

        returnString = ""

        while pointerOne < len(word1) and pointerTwo < len(word2):
            returnString += word1[pointerOne]
            returnString += word2[pointerTwo]
            pointerOne += 1
            pointerTwo += 1

        while pointerOne < len(word1):
            returnString += word1[pointerOne]
            pointerOne += 1
        
        while pointerTwo < len(word2):
            returnString += word2[pointerTwo]
            pointerTwo += 1
            
        





        return returnString

        