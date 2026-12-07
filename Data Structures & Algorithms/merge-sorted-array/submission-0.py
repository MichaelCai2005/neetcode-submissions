class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m-1
        j = n-1
        k = m + n - 1
        # pointers for where to go

        # we need to compare the elements and merge them together. Use some sort of merge sort. treated as two subarrays nums1 and nums2. 
        L = nums1[:m]
        R = nums2
        # start with the max and right side
        while i >= 0 and j >= 0:
            if L[i] >= R[j]:
                nums1[k] = L[i]
                i -= 1
            else:
                nums1[k] = R[j]
                j -= 1
            k -= 1
        
        while i >= 0:
            nums1[k] = L[i]
            i -= 1
            k -= 1

        while j >= 0:
            nums1[k] = R[j] 
            j -= 1
            k -= 1
        
        return nums1
