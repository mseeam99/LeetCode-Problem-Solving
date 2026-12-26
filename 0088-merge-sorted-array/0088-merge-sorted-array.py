class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        onePointer = m-1
        twoPointer = n-1
        index = m+n-1

        while onePointer >= 0 and twoPointer >= 0:
            if nums1[onePointer] < nums2[twoPointer]:
                #nums2 bigger
                nums1[index] = nums2[twoPointer]
                index -= 1 
                twoPointer -= 1
            else:
                #nums1 bigger
                nums1[index] = nums1[onePointer]
                index -= 1 
                onePointer -= 1
        
        while twoPointer >= 0:
            nums1[index] = nums2[twoPointer]
            index -= 1 
            twoPointer -= 1