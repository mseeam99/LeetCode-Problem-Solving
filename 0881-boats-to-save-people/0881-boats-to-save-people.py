class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:

        if sum(people) < limit:
            return len(people)//2

        people.sort()

        print(people)

        leftPointer = 0
        rightPointer = len(people)-1
        totalBoatNeeded = 0

        while leftPointer <= rightPointer:

            if people[leftPointer] + people[rightPointer] == limit:
                totalBoatNeeded += 1
                leftPointer += 1
                rightPointer -= 1

            elif people[rightPointer] == limit:
                totalBoatNeeded += 1
                rightPointer -= 1

            elif people[leftPointer] == limit:
                totalBoatNeeded += 1
                leftPointer += 1

            elif people[leftPointer] + people[rightPointer] < limit:
                totalBoatNeeded += 1
                leftPointer += 1
                rightPointer -= 1
            
            elif people[leftPointer] + people[rightPointer] > limit:
                totalBoatNeeded += 1
                rightPointer -= 1

        return totalBoatNeeded
