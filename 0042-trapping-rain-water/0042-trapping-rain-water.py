class Solution:
    def trap(self, height):

        leftPointer = 0
        rightPointer = len(height)-1

        leftMax = 0
        rightMax = 0

        areaTrapped = 0

        for i in range(len(height)):
            if height[i] != 0:
                leftPointer = i
                leftMax = height[i]
                break
        
        for i in range(len(height)-1,-1,-1):
            if height[i] != 0:
                rightPointer = i
                rightMax = height[i]
                break

        while leftPointer <= rightPointer:
            leftMax = max(leftMax, height[leftPointer])
            rightMax = max(rightMax, height[rightPointer])


            if height[leftPointer] <= height[rightPointer]:
                

                currentCaptured = min(leftMax,rightMax)-height[leftPointer]
                
                if currentCaptured > 0:
                    areaTrapped += currentCaptured

                leftPointer += 1
                

            elif height[leftPointer] > height[rightPointer]:
                
                currentCaptured = min(leftMax,rightMax)-height[rightPointer]
                if currentCaptured > 0:
                    areaTrapped += currentCaptured

                
                rightPointer -= 1

        return areaTrapped






