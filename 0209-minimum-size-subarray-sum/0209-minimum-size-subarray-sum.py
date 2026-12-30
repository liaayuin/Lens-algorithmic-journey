class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        currentSum = 0
        minLength = float('inf')
        for right in range(len(nums)):
            currentSum += nums[right]

            while currentSum >= target:
                length = right - left + 1
                minLength = min(minLength, length)

                currentSum -= nums[left]
                left += 1

        if minLength == float('inf'):
            return 0

        return minLength
        