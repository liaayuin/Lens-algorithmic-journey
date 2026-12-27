class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        indx1 = m -1
        indx2 = n -1
        k = m + n -1
        while indx1 >= 0 and indx2 >= 0:
            if nums1[indx1] < nums2[indx2]:
                nums1[k] = nums2[indx2]
                indx2 -= 1
                k -= 1
            else:
                nums1[k] = nums1[indx1]
                indx1 -= 1
                k -= 1
        while indx2 >= 0:
            nums1[k] = nums2[indx2]
            k -= 1
            indx2 -= 1