class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        leftpointer = 0
        rightPointer = len(numbers)-1


        while leftpointer <= rightPointer:
            if numbers[leftpointer] + numbers[rightPointer] == target:
                return [leftpointer+1,rightPointer+1]
            elif numbers[leftpointer] + numbers[rightPointer] < target:
                leftpointer += 1
            elif numbers[leftpointer] + numbers[rightPointer] > target:
                rightPointer -= 1



        