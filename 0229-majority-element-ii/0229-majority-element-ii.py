class Solution:
    def majorityElement(self, nums: list[int], k: int = 3) -> list[int]:

        k = 3

        candidates = {}

        # Phase 1: Find potential majority elements
        for i in range(len(nums)):

            # If current number is already a candidate
            if nums[i] in candidates:
                candidates[nums[i]] += 1

            # If we have an empty candidate slot
            elif len(candidates) < k - 1:
                candidates[nums[i]] = 1

            # Otherwise decrement all counters
            else:
                for key in list(candidates):
                    candidates[key] -= 1

                    if candidates[key] == 0:
                        del candidates[key]

        # Phase 2: Reset counters
        for key in candidates:
            candidates[key] = 0

        # Count actual frequencies
        for i in range(len(nums)):
            if nums[i] in candidates:
                candidates[nums[i]] += 1

        # Phase 3: Verify majority elements
        result = []

        for key in candidates:
            if candidates[key] > len(nums) // k:
                result.append(key)

        return result