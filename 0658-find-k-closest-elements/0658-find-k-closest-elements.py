class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        index = 0
        found = False

        if x < arr[0]:
            index = 0
            found = True

        if found == False:
            if x > arr[len(arr)-1]:
                index = len(arr)-1
                found = True

        if found == False:
            for i in range(len(arr)):
                if arr[i] == x:
                    index = i
                    found = True
                    break
        
        minDiff = float("inf")
        if found == False:
            for i in range(len(arr)):
                if abs(x - arr[i]) < minDiff:
                    minDiff = abs(x - arr[i])
                    index = i
        
        answer = []
       
        if index == 0:
            for i in range(k):
                answer.append(arr[i])
            answer.sort()
            return answer
        
        if index == len(arr)-1:
            for i in range(len(arr)-k,len(arr)):
                answer.append(arr[i])
            answer.sort()
            return answer
        
        answer.append(arr[index])

        leftPointer = index-1
        rightPointer = index+1
        
        while leftPointer >= 0 and rightPointer < len(arr):
            if len(answer) >= k:
                break
            leftDiff = abs(arr[leftPointer] - x)
            rightDiff = abs(arr[rightPointer] - x)

            if leftDiff <= rightDiff:
                answer.append(arr[leftPointer])
                leftPointer -= 1

            else:
                answer.append(arr[rightPointer])
                rightPointer += 1
            
            

        if len(answer) < k:
            if leftPointer < 0:
                while len(answer) < k:
                    answer.append(arr[rightPointer])
                    rightPointer += 1
            elif rightPointer > len(arr)-1:
                while len(answer) < k:
                    answer.append(arr[leftPointer])
                    leftPointer -= 1


            
        answer.sort()
        return answer
