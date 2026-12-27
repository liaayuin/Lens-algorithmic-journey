class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        result = list(range(len(nums)))
        left = 0
        right = len(nums) - 1
        k = len(nums) - 1
        while right >= left:
            if nums[left]**2 < nums[right]**2:
                result[k] = (nums[right]**2)
                right -= 1
            else:
                result[k] = (nums[left]**2)
                left += 1
            k -= 1
        return result