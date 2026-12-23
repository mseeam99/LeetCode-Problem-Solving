class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        k = 3
        n = len(nums)
        candidates = {}

        # Phase 1: Find potential candidates
        for num in nums:

            # Case 1: Already a candidate
            if num in candidates:
                candidates[num] += 1

            # Case 2: Empty candidate slot available
            elif len(candidates) < k - 1:
                candidates[num] = 1

            # Case 3: Cancel out k distinct elements
            else:
                for key in list(candidates.keys()):
                    candidates[key] -= 1

                    if candidates[key] == 0:
                        del candidates[key]

        # Phase 2: Reset candidate counts
        for key in candidates:
            candidates[key] = 0

        # Count actual frequencies
        for num in nums:
            if num in candidates:
                candidates[num] += 1

        # Verify candidates
        result = []

        for key in candidates:
            if candidates[key] > n // k:
                result.append(key)

        return result