class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result1 = set(nums1)
        result = set()
        for i in nums2:
            if i in result1:
                result.add(i)
        return list(result)