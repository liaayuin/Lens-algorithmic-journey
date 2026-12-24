class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        counts = {}
        result = []
        for i in nums1:
            if i not in counts:
                counts[i] = 1
            else:
                counts[i] += 1
        for i in nums2:
            if i not in counts or counts[i] == 0:
                continue
            else:
                result.append(i)
                counts[i] -= 1
        return result


        